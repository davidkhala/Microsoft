from typing import Protocol

BASE_URL = "https://graph.microsoft.com/v1.0"
DEFAULT_SCOPE = "https://graph.microsoft.com/.default"


class _AccessToken(Protocol):
    token: str


class TokenProvider(Protocol):
    def get_token(self, *scopes: str) -> _AccessToken: ...
