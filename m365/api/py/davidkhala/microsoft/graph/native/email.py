import asyncio
from collections.abc import Iterable
from os import PathLike

from msgraph.generated.models.body_type import BodyType
from msgraph.generated.models.email_address import EmailAddress
from msgraph.generated.models.file_attachment import FileAttachment
from msgraph.generated.models.item_body import ItemBody
from msgraph.generated.models.message import Message
from msgraph.generated.models.recipient import Recipient
from msgraph.generated.users.item.send_mail.send_mail_post_request_body import (
    SendMailPostRequestBody,
)

from davidkhala.microsoft.graph.email import (
    ContentType,
    normalize_addresses,
    read_attachment,
)
from davidkhala.microsoft.graph.native import Graph

_BODY_TYPE_MAP: dict[ContentType, BodyType] = {
    "Text": BodyType.Text,
    "HTML": BodyType.Html,
}


class Email(Graph):
    """Microsoft Graph Mail send client backed by official `msgraph-sdk`."""

    @staticmethod
    def _to_recipients(addresses: str | Iterable[str]) -> list[Recipient]:
        return [
            Recipient(email_address=EmailAddress(address=addr))
            for addr in normalize_addresses(addresses)
        ]

    @staticmethod
    def _build_attachment(path: PathLike | str) -> FileAttachment:
        att = read_attachment(path)
        return FileAttachment(
            odata_type="#microsoft.graph.fileAttachment",
            name=att.name,
            content_type=att.content_type,
            content_bytes=att.content_bytes,
        )

    @classmethod
    def build_request_body(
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
    ) -> SendMailPostRequestBody:
        """Build a typed `SendMailPostRequestBody` for `msgraph-sdk`."""
        to_recipients = cls._to_recipients(to)
        if not to_recipients:
            raise ValueError("at least one recipient in 'to' is required")

        body_type = _BODY_TYPE_MAP.get(content_type)
        if body_type is None:
            raise ValueError(f"Unsupported content_type: {content_type!r}")

        cc_recipients = cls._to_recipients(cc) if cc is not None else []
        bcc_recipients = cls._to_recipients(bcc) if bcc is not None else []
        attachment_items = (
            [cls._build_attachment(p) for p in attachments]
            if attachments is not None
            else []
        )

        message = Message(
            subject=subject,
            body=ItemBody(
                content_type=body_type,
                content=body,
            ),
            to_recipients=to_recipients,
            cc_recipients=cc_recipients or None,
            bcc_recipients=bcc_recipients or None,
            attachments=attachment_items or None,
        )
        return SendMailPostRequestBody(
            message=message,
            save_to_sent_items=save_to_sent_items,
        )

    async def send_async(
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
        """Send an email asynchronously via `GraphServiceClient`."""
        if self.client is None:
            raise RuntimeError(
                "GraphServiceClient is not initialized; call with_client_secret() or with_credential() first"
            )

        request_body = self.build_request_body(
            to,
            subject,
            body,
            cc=cc,
            bcc=bcc,
            content_type=content_type,
            attachments=attachments,
            save_to_sent_items=save_to_sent_items,
        )
        if sender:
            await self.client.users.by_user_id(sender).send_mail.post(request_body)
        else:
            await self.client.me.send_mail.post(request_body)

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
        """Synchronous wrapper around `send_async`."""
        asyncio.run(
            self.send_async(
                to,
                subject,
                body,
                sender=sender,
                cc=cc,
                bcc=bcc,
                content_type=content_type,
                attachments=attachments,
                save_to_sent_items=save_to_sent_items,
            )
        )
