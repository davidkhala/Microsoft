from abc import abstractmethod, ABC
from typing import Self

BASE_URL = "https://graph.microsoft.com/v1.0"
DEFAULT_SCOPE = "https://graph.microsoft.com/.default"
from davidkhala.azure import AzTokenCredential


class Graph(ABC):

    def __init__(self, tenant_id: str):
        super().__init__()
        self.tenant = tenant_id

    @abstractmethod
    def with_client_secret(self, client_id: str, client_secret: str) -> Self: ...

    @abstractmethod
    def with_credential(self, credential: AzTokenCredential) -> Self: ...
