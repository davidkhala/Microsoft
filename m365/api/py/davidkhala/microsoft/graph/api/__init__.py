from typing import Self

from davidkhala.azure import AzTokenCredential
from davidkhala.azure.http import HttpClientSecretCredential
from davidkhala.utils.http_request import Request
from davidkhala.microsoft.graph import DEFAULT_SCOPE, Graph as Base


class Graph(Base, Request):
    """Lightweight Microsoft Graph v1.0 REST client."""

    def with_client_secret(self, client_id: str, client_secret: str) -> Self:
        """Authenticate using OAuth 2.0 client credentials flow."""
        credential = HttpClientSecretCredential(self.tenant, client_id, client_secret)
        return self.with_credential(credential)

    def with_credential(self, credential: AzTokenCredential) -> Self:
        """Authenticate using any credential providing `get_token(...)`."""
        token = credential.get_token(DEFAULT_SCOPE, tenant_id=self.tenant).token
        self.set_bearer(token)
        return self
