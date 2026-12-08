import base64
from collections.abc import Iterable
from os import PathLike
from urllib.parse import quote

from davidkhala.microsoft.graph import BASE_URL
from davidkhala.microsoft.graph.api import Graph
from davidkhala.microsoft.graph.email import (
    ContentType,
    normalize_addresses,
    read_attachment,
)


class Email(Graph):
    """Microsoft Graph Mail send client using direct REST requests."""

    @staticmethod
    def _normalize_recipients(addresses: str | Iterable[str]) -> list[dict]:
        return [{"emailAddress": {"address": addr}} for addr in normalize_addresses(addresses)]

    @staticmethod
    def _build_attachment(path: PathLike | str) -> dict:
        att = read_attachment(path)
        content_bytes = base64.b64encode(att.content_bytes).decode("ascii")
        return {
            "@odata.type": "#microsoft.graph.fileAttachment",
            "name": att.name,
            "contentType": att.content_type,
            "contentBytes": content_bytes,
        }

    @classmethod
    def build_payload(
        cls,
        to: str | Iterable[str],
        subject: str,
        body: str,
        *,
        cc: str | Iterable[str] | None = None,
        bcc: str | Iterable[str] | None = None,
        content_type: ContentType = "Text",
        attachments: Iterable[PathLike | str] | None = None,
        save_to_sent_items: bool = True,
    ) -> dict:
        """Build a Microsoft Graph sendMail JSON request payload."""
        to_recipients = cls._normalize_recipients(to)
        if not to_recipients:
            raise ValueError("at least one recipient in 'to' is required")

        message: dict = {
            "subject": subject,
            "body": {
                "contentType": content_type,
                "content": body,
            },
            "toRecipients": to_recipients,
        }

        if cc is not None:
            cc_recipients = cls._normalize_recipients(cc)
            if cc_recipients:
                message["ccRecipients"] = cc_recipients

        if bcc is not None:
            bcc_recipients = cls._normalize_recipients(bcc)
            if bcc_recipients:
                message["bccRecipients"] = bcc_recipients

        if attachments is not None:
            attachment_items = [cls._build_attachment(p) for p in attachments]
            if attachment_items:
                message["attachments"] = attachment_items

        return {
            "message": message,
            "saveToSentItems": save_to_sent_items,
        }

    def send(
        self,
        to: str | Iterable[str],
        subject: str,
        body: str,
        *,
        sender: str | None = None,
        cc: str | Iterable[str] | None = None,
        bcc: str | Iterable[str] | None = None,
        content_type: ContentType = "Text",
        attachments: Iterable[PathLike | str] | None = None,
        save_to_sent_items: bool = True,
    ) -> None:
        """Send an email via Microsoft Graph `/users/{sender}/sendMail` or `/me/sendMail`."""
        payload = self.build_payload(
            to,
            subject,
            body,
            cc=cc,
            bcc=bcc,
            content_type=content_type,
            attachments=attachments,
            save_to_sent_items=save_to_sent_items,
        )
        url = (
            f"{BASE_URL}/users/{quote(sender, safe='@')}/sendMail"
            if sender
            else f"{BASE_URL}/me/sendMail"
        )
        return self.request(url, method="POST", json=payload)
