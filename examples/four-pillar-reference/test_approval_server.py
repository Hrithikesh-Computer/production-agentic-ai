from __future__ import annotations

import threading
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from approval_server import make_handler
from state_store import StateStore


def _server(store):
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(store))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, thread, f"http://127.0.0.1:{server.server_port}"


def test_approval_post_requires_csrf_token(tmp_path):
    store = StateStore(tmp_path / "csrf.sqlite3")
    approval_id = store.create_approval(
        "crm:update:status",
        {"account_id": "synthetic-csrf", "status": "reviewed"},
        requester="demo-agent",
    )
    server, thread, base = _server(store)
    try:
        body = urlencode({
            "approval_id": approval_id,
            "reviewer": "reviewer@example.test",
            "reason": "test",
            "decision": "approved",
        }).encode()
        request = Request(base + "/decision", data=body, method="POST")
        try:
            urlopen(request, timeout=3)
            raise AssertionError("POST without CSRF token unexpectedly succeeded")
        except HTTPError as exc:
            assert exc.code == 403
        assert store.get_approval(approval_id)["status"] == "pending"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)


def test_csrf_token_is_single_use(tmp_path):
    store = StateStore(tmp_path / "csrf-once.sqlite3")
    approval_id = store.create_approval(
        "crm:update:status",
        {"account_id": "synthetic-csrf-once", "status": "reviewed"},
        requester="demo-agent",
    )
    server, thread, base = _server(store)
    try:
        with urlopen(base + "/", timeout=3) as response:
            page = response.read().decode()
            cookie = response.headers.get("Set-Cookie").split(";", 1)[0]
        import re

        token = re.search(r'name="csrf_token" value="([^"]+)"', page).group(1)
        body = urlencode({
            "approval_id": approval_id,
            "reviewer": "reviewer@example.test",
            "reason": "approved in test",
            "decision": "approved",
            "csrf_token": token,
        }).encode()
        request = Request(
            base + "/decision",
            data=body,
            headers={"Cookie": cookie, "Origin": base},
            method="POST",
        )
        with urlopen(request, timeout=3) as response:
            # urllib follows the 303 redirect and returns the queue page.
            assert response.status == 200
        replay = Request(
            base + "/decision",
            data=body,
            headers={"Cookie": cookie, "Origin": base},
            method="POST",
        )
        try:
            urlopen(replay, timeout=3)
            raise AssertionError("Replayed CSRF token unexpectedly succeeded")
        except HTTPError as exc:
            assert exc.code == 403
        assert store.get_approval(approval_id)["status"] == "approved"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)
