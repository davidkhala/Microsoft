import os
import unittest

from davidkhala.microsoft.graph.api.email import Email as ApiEmail
from davidkhala.microsoft.graph.native.email import Email as NativeEmail

TENANT_ID = os.environ.get("TENANT_ID") or 'c2a38aca-e9c7-4647-8dcd-9185476159ae'
CLIENT_ID = os.environ.get("CLIENT_ID")
CLIENT_SECRET = os.environ.get("CLIENT_SECRET")
SENDER_EMAIL = 'admin@davidkhalahotmail.onmicrosoft.com'
RECIPIENT_EMAIL = 'david-khala@hotmail.com'
LIVE_READY = all([TENANT_ID, CLIENT_ID, CLIENT_SECRET, SENDER_EMAIL, RECIPIENT_EMAIL])


class EmailTests(unittest.TestCase):

    def test_send_api(self):
        client = ApiEmail(TENANT_ID)
        client.with_client_secret(CLIENT_ID, CLIENT_SECRET)
        client.send(
            sender=SENDER_EMAIL,
            to=RECIPIENT_EMAIL,
            subject="Microsoft Graph sendMail test (api)",
            body="Sent via davidkhala.microsoft.graph.api.email.Email",
        )

    def test_send_native(self):
        client = NativeEmail(TENANT_ID).with_client_secret(CLIENT_ID, CLIENT_SECRET)
        client.send(
            sender=SENDER_EMAIL,
            to=RECIPIENT_EMAIL,
            subject="Microsoft Graph sendMail test (native)",
            body="Sent via davidkhala.microsoft.graph.native.email.Email",
        )


if __name__ == "__main__":
    unittest.main()
