# kintisoft_sdk/client.py

from __future__ import annotations

from typing import Optional

from .http_client import HttpClient, HttpClientOptions
from .prospects import ProspectsModule


class KintiSoftClientOptions(HttpClientOptions):
    """
    Alias para mantener la misma semántica que en el SDK JS.
    """
    ...


class KintiSoftClient:
    """
    Cliente principal del SDK de KintiSoft.
    """

    def __init__(
        self,
        tenant: str,
        api_key: str,
        base_url_override: Optional[str] = None,
        timeout: float = 10.0,
    ) -> None:
        options = HttpClientOptions(
            tenant=tenant,
            api_key=api_key,
            base_url_override=base_url_override,
            timeout=timeout,
        )
        self._http = HttpClient(options)

        # módulos
        self.prospects = ProspectsModule(self._http)
