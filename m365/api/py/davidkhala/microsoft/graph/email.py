import mimetypes
from collections.abc import Iterable
from dataclasses import dataclass
from os import PathLike
from pathlib import Path
from typing import Literal

ContentType = Literal["Text", "HTML"]


@dataclass(frozen=True)
class AttachmentData:
    """Normalized file attachment metadata and raw bytes."""

    name: str
    content_type: str
    content_bytes: bytes


def normalize_addresses(addresses: str | Iterable[str]) -> list[str]:
    """Normalize a single address or iterable of addresses into a list of non-empty strings."""
    items = [addresses] if isinstance(addresses, str) else addresses
    return [addr for addr in items if addr]


def read_attachment(path: PathLike | str) -> AttachmentData:
    """Read a local file and infer its MIME content type."""
    p = Path(path)
    content_type = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    return AttachmentData(
        name=p.name,
        content_type=content_type,
        content_bytes=p.read_bytes(),
    )
