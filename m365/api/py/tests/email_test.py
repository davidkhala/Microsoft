import importlib.util
import os
import unittest

HAS_API = importlib.util.find_spec("davidkhala.utils.http_request") is not None
HAS_NATIVE = importlib.util.find_spec("msgraph") is not None

if HAS_API:
    from davidkhala.microsoft.graph.api.email import Email as ApiEmail

if HAS_NATIVE:
    from davidkhala.microsoft.graph.native.email import Email as NativeEmail

TENANT_ID = 'c2a38aca-e9c7-4647-8dcd-9185476159ae'
CLIENT_ID = '55680502-c208-43c2-a220-2533f7eb6e76'
CLIENT_SECRET = os.environ.get("CLIENT_SECRET")
SENDER_EMAIL = 'admin@davidkhalahotmail.onmicrosoft.com'
RECIPIENT_EMAIL = 'david-khala@hotmail.com'
LIVE_READY = all([TENANT_ID, CLIENT_ID, CLIENT_SECRET, SENDER_EMAIL, RECIPIENT_EMAIL])


class EmailTests(unittest.TestCase):
    @unittest.skipUnless(
        HAS_API and LIVE_READY,
        "Requires extra 'api' and TENANT_ID, CLIENT_ID, CLIENT_SECRET, SENDER_EMAIL, RECIPIENT_EMAIL",
    )
    def test_send_api(self):
        client = ApiEmail(TENANT_ID).with_client_secret(CLIENT_ID, CLIENT_SECRET)
        client.send(
            sender=SENDER_EMAIL,
            to=RECIPIENT_EMAIL,
            subject="Microsoft Graph sendMail test (api)",
            body="Sent via davidkhala.microsoft.graph.api.email.Email",
        )

    @unittest.skipUnless(
        HAS_NATIVE and LIVE_READY,
        "Requires extra 'native' and TENANT_ID, CLIENT_ID, CLIENT_SECRET, SENDER_EMAIL, RECIPIENT_EMAIL",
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
