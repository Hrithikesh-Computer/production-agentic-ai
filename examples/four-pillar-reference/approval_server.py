# ruff: noqa: E501
"""Loopback-only approval UI for the SQLite demo queue.

Development reference only: it has no authentication. Bind to 127.0.0.1 and do
not expose this server to a network or use it for real approvals.
"""
from __future__ import annotations

import argparse
import hmac
import html
import secrets
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from state_store import ApprovalAlreadyDecidedError, ApprovalNotFoundError, StateStore


def make_handler(store: StateStore):
    class Handler(BaseHTTPRequestHandler):
        csrf_tokens: set[str] = set()
        def _send(self, status: int, body: str, content_type: str = "text/html; charset=utf-8", headers: dict[str, str] | None = None):
            encoded = body.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(encoded)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'")
            for key, value in (headers or {}).items():
                self.send_header(key, value)
            self.end_headers()
            self.wfile.write(encoded)

        def do_GET(self):
            if urlparse(self.path).path != "/":
                self._send(404, "Not found")
                return
            token = secrets.token_urlsafe(32)
            self.csrf_tokens.add(token)
            cards = []
            for item in store.pending_approvals():
                aid = html.escape(item["approval_id"])
                action = html.escape(item["action"])
                cards.append(
                    f"""<article><h2>{action}</h2><code>{aid}</code>
                    <form method="post" action="/decision">
                    <input type="hidden" name="approval_id" value="{aid}"><input type="hidden" name="csrf_token" value="{token}">
                    <label>Reviewer identity <input name="reviewer" required maxlength="120"></label>
                    <label>Reason <input name="reason" required maxlength="500"></label>
                    <button name="decision" value="approved">Approve</button>
                    <button name="decision" value="rejected">Reject</button>
                    </form></article>"""
                )
            page = """<!doctype html><html><head><meta charset="utf-8">
            <meta name="viewport" content="width=device-width">
            <title>Local approval queue</title>
            <style>body{font:16px system-ui;max-width:850px;margin:2rem auto;padding:0 1rem}
            article{border:1px solid #aaa;border-radius:8px;padding:1rem;margin:1rem 0}
            label{display:block;margin:.7rem 0}input{padding:.4rem;max-width:100%}
            button{padding:.5rem;margin-right:.5rem}</style></head><body>
            <h1>Local approval queue</h1>
            <p>Development only. This page has no authentication. Keep it on localhost.</p>""" + (
                "".join(cards) or "<p>No pending approvals.</p>"
            ) + "</body></html>"
            self._send(200, page, headers={"Set-Cookie": f"approval_csrf={token}; HttpOnly; SameSite=Strict; Path=/; Max-Age=900"})

        def do_POST(self):
            if urlparse(self.path).path != "/decision":
                self._send(404, "Not found")
                return
            host = self.headers.get("Host", "").split(":")[0].strip("[]").lower()
            if host not in {"127.0.0.1", "localhost", "::1"}:
                self._send(403, "Invalid host")
                return
            origin = self.headers.get("Origin")
            if origin and urlparse(origin).netloc != self.headers.get("Host"):
                self._send(403, "Invalid origin")
                return
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 8192:
                self._send(400, "Invalid request size")
                return
            from urllib.parse import parse_qs
            form = parse_qs(self.rfile.read(length).decode("utf-8"), strict_parsing=True)
            cookie = self.headers.get("Cookie", "")
            cookie_token = next((part.strip().split("=", 1)[1] for part in cookie.split(";") if part.strip().startswith("approval_csrf=")), "")
            form_token = form.get("csrf_token", [""])[0]
            if not cookie_token or not form_token or not hmac.compare_digest(cookie_token, form_token) or form_token not in self.csrf_tokens:
                self._send(403, "CSRF validation failed; reload the approval queue")
                return
            self.csrf_tokens.discard(form_token)
            try:
                store.decide_approval(
                    form["approval_id"][0],
                    reviewer=form["reviewer"][0],
                    reason=form["reason"][0],
                    decision=form["decision"][0],
                )
            except (KeyError, ValueError, ApprovalNotFoundError, ApprovalAlreadyDecidedError) as exc:
                self._send(400, html.escape(str(exc)))
                return
            self.send_response(303)
            self.send_header("Location", "/")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()

        def log_message(self, fmt, *args):
            # Avoid logging request bodies or reviewer-supplied text.
            super().log_message(fmt, *args)

    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", default="demo-state.sqlite3")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if args.host not in {"127.0.0.1", "::1", "localhost"}:
        parser.error("approval UI must bind to loopback only")
    server = ThreadingHTTPServer((args.host, args.port), make_handler(StateStore(args.db)))
    print(f"Local approval UI: http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
