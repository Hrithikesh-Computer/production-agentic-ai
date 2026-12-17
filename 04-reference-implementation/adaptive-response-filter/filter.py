from __future__ import annotations

import hashlib
import uuid
from dataclasses import dataclass

from chunker import is_json_object, semantic_split
from envelope import (
    MAX_ENVELOPE_CHUNKS,
    MAX_MESSAGE_PAYLOAD_BYTES,
    WireEnvelope,
)
from policy import DeliveryPolicy

Chunk = WireEnvelope


@dataclass
class FilterResult:
    mode: str
    payload: str
    chunks: list[Chunk]
    threshold_bytes: int


def build_envelopes(
    payload_bytes: bytes,
    policy: DeliveryPolicy,
    authentication_key: bytes,
    message_id: str | None = None,
) -> list[WireEnvelope]:
    """Split and authenticate each payload fragment under one message ID."""
    if len(payload_bytes) > MAX_MESSAGE_PAYLOAD_BYTES:
        raise ValueError(
            "payload exceeds protocol maximum of "
            f"{MAX_MESSAGE_PAYLOAD_BYTES} bytes"
        )

    active_message_id = uuid.uuid4().hex if message_id is None else message_id
    if not policy.should_chunk(payload_bytes):
        return [
            WireEnvelope.from_bytes(
                sequence=0,
                total_chunks=1,
                payload=payload_bytes,
                is_final=True,
                message_id=active_message_id,
                authentication_key=authentication_key,
                message_digest=hashlib.sha256(payload_bytes).hexdigest(),
            )
        ]

    chunk_bytes_list = semantic_split(
        payload_bytes,
        policy.max_chunk_bytes,
        max_chunks=MAX_ENVELOPE_CHUNKS,
    )
    if len(chunk_bytes_list) > MAX_ENVELOPE_CHUNKS:
        raise ValueError(
            f"total_chunks exceeds protocol maximum of {MAX_ENVELOPE_CHUNKS}"
        )
    message_digest = hashlib.sha256(payload_bytes).hexdigest()
    merge_mode = (
        "json-object"
        if is_json_object(payload_bytes)
        and all(is_json_object(chunk) for chunk in chunk_bytes_list)
        else "concat"
    )
    total_chunks = len(chunk_bytes_list)
    return [
        WireEnvelope.from_bytes(
            sequence=index,
            total_chunks=total_chunks,
            payload=chunk_bytes,
            is_final=index == total_chunks - 1,
            message_id=active_message_id,
            authentication_key=authentication_key,
            merge_mode=merge_mode,
            message_digest=message_digest,
        )
        for index, chunk_bytes in enumerate(chunk_bytes_list)
    ]


class AdaptiveResponseFilter:
    """Choose full delivery or construct validated semantic chunks."""

    def __init__(
        self,
        threshold_bytes: int = 128_000,
        max_chunk_bytes: int = 64_000,
        *,
        authentication_key: bytes,
    ) -> None:
        self.authentication_key = authentication_key
        self.policy = DeliveryPolicy(
            threshold_bytes=threshold_bytes,
            max_chunk_bytes=max_chunk_bytes,
        )

    @property
    def threshold_bytes(self) -> int:
        return self.policy.threshold_bytes

    @property
    def max_chunk_bytes(self) -> int:
        return self.policy.max_chunk_bytes

    def build(self, payload: str) -> FilterResult:
        payload_bytes = payload.encode("utf-8")
        envelopes = build_envelopes(
            payload_bytes,
            self.policy,
            authentication_key=self.authentication_key,
        )
        if not self.policy.should_chunk(payload_bytes):
            return FilterResult(
                mode="full",
                payload=payload,
                chunks=[],
                threshold_bytes=self.threshold_bytes,
            )

        return FilterResult(
            mode="chunked",
            payload=payload,
            chunks=envelopes,
            threshold_bytes=self.threshold_bytes,
        )
