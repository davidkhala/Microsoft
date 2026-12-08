from typing import Self

from azure.core.credentials import TokenCredential
from azure.core.credentials_async import AsyncTokenCredential
from davidkhala.azure.auth import from_service_principal
from msgraph import GraphServiceClient

from davidkhala.microsoft.graph import DEFAULT_SCOPE, Graph as Base


class Graph(Base):
    """Microsoft Graph Python SDK (`msgraph-sdk`) client wrapper."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.client: GraphServiceClient

    def with_client_secret(
            self,
            client_id: str,
            client_secret: str,
    ) -> Self:
        credential = from_service_principal(self.tenant, client_id, client_secret)
        return self.with_credential(credential)

    def with_credential(
            self,
            credential: TokenCredential | AsyncTokenCredential,
    ) -> Self:
        self.client = GraphServiceClient(credentials=credential, scopes=[DEFAULT_SCOPE])
        return self
