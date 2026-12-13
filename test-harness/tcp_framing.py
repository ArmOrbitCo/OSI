"""Offline framing helpers for OSI-ETH-TCP-1 conformance tests.

This module does not open sockets or implement TLS.
"""

import json


DEFAULT_MAX_BODY = 65_536
HARD_MAX_BODY = 1_048_576


class FrameError(ValueError):
    """Raised when an OSI reference-binding record is invalid."""


def _reject_json_constant(value: str):
    raise ValueError(f"invalid JSON number {value}")


def _unique_object(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON member {key!r}")
        result[key] = value
    return result


def encode_record(message: dict, max_body: int = DEFAULT_MAX_BODY) -> bytes:
    if not 1 <= max_body <= HARD_MAX_BODY:
        raise ValueError("max_body must be within the OSI hard limit")
    if not isinstance(message, dict):
        raise TypeError("OSI message must be a JSON object")
    body = json.dumps(
        message, ensure_ascii=False, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")
    if not body or len(body) > max_body:
        raise FrameError(f"record body length {len(body)} exceeds limit {max_body}")
    return len(body).to_bytes(4, byteorder="big", signed=False) + body


class FrameDecoder:
    def __init__(self, max_body: int = DEFAULT_MAX_BODY):
        if not 1 <= max_body <= HARD_MAX_BODY:
            raise ValueError("max_body must be within the OSI hard limit")
        self.max_body = max_body
        self._buffer = bytearray()

    def feed(self, chunk: bytes) -> list[dict]:
        self._buffer.extend(chunk)
        messages = []
        while len(self._buffer) >= 4:
            body_length = int.from_bytes(self._buffer[:4], byteorder="big")
            if body_length == 0 or body_length > self.max_body:
                self._buffer.clear()
                raise FrameError(f"invalid record body length {body_length}")
            frame_length = 4 + body_length
            if len(self._buffer) < frame_length:
                break
            body = bytes(self._buffer[4:frame_length])
            del self._buffer[:frame_length]
            try:
                message = json.loads(
                    body.decode("utf-8"),
                    object_pairs_hook=_unique_object,
                    parse_constant=_reject_json_constant,
                )
            except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as error:
                self._buffer.clear()
                raise FrameError(f"invalid UTF-8 JSON record: {error}") from error
            if not isinstance(message, dict):
                self._buffer.clear()
                raise FrameError("record body must be one JSON object")
            messages.append(message)
        return messages

    def finish(self) -> None:
        if self._buffer:
            self._buffer.clear()
            raise FrameError("stream ended with an incomplete record")
