from collections.abc import Sequence
from typing import Self

from azure.core.credentials import TokenCredential
from azure.core.credentials_async import AsyncTokenCredential
from azure.identity import ClientSecretCredential
from msgraph import GraphServiceClient

from davidkhala.microsoft.graph import DEFAULT_SCOPE


class Graph:
    """Official Microsoft Graph Python SDK (`msgraph-sdk`) client wrapper."""

    scope = DEFAULT_SCOPE

    def __init__(self, tenant: str | None = None):
        self.tenant = tenant
        self.client: GraphServiceClient | None = None

    def with_client_secret(
        self,
        client_id: str,
        client_secret: str,
        scopes: Sequence[str] | None = None,
    ) -> Self:
        """Authenticate using `azure.identity.ClientSecretCredential`."""
        if not self.tenant:
            raise ValueError("tenant is required for client_secret authentication")

        credential = ClientSecretCredential(self.tenant, client_id, client_secret)
        return self.with_credential(credential, scopes=scopes)

    def with_credential(
        self,
        credential: TokenCredential | AsyncTokenCredential,
        scopes: Sequence[str] | None = None,
    ) -> Self:
        """Authenticate using an Azure `TokenCredential` or `AsyncTokenCredential`."""
        resolved_scopes = list(scopes) if scopes is not None else [self.scope]
        self.client = GraphServiceClient(credentials=credential, scopes=resolved_scopes)
        return self
