from typing import Self

from davidkhala.microsoft.graph import BASE_URL, DEFAULT_SCOPE, TokenProvider
from davidkhala.utils.http_request import Request


class Graph(Request):
    """Lightweight Microsoft Graph v1.0 REST client."""

    base_url = BASE_URL
    scope = DEFAULT_SCOPE

    def __init__(self, tenant: str | None = None):
        super().__init__()
        self.tenant = tenant

    def with_client_secret(self, client_id: str, client_secret: str) -> Self:
        """Authenticate using OAuth 2.0 client credentials flow."""
        if not self.tenant:
            raise ValueError("tenant is required for client_secret authentication")

        # Clear any stale bearer header before requesting a new token.
        self.options["headers"].pop("Authorization", None)
        url = f"https://login.microsoftonline.com/{self.tenant}/oauth2/v2.0/token"
        r = self.request(
            url,
            method="POST",
            data={
                "grant_type": "client_credentials",
                "client_id": client_id,
                "client_secret": client_secret,
                "scope": self.scope,
            },
        )
        self.set_bearer(r["access_token"])
        return self

    def with_credential(self, credential: TokenProvider) -> Self:
        """Authenticate using an Azure TokenCredential-compatible provider."""
        token = credential.get_token(self.scope).token
        self.set_bearer(token)
        return self
