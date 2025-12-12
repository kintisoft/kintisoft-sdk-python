# kintisoft_sdk/http_client.py

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional

import requests

from .exceptions import KintiSoftError


@dataclass
class HttpClientOptions:
    tenant: str
    api_key: str
    base_url_override: Optional[str] = None
    timeout: float = 10.0  # segundos


class HttpClient:
    def __init__(self, options: HttpClientOptions):
        if not options.tenant:
            raise KintiSoftError("tenant is required")
        if not options.api_key:
            raise KintiSoftError("api_key is required")

        self._tenant = options.tenant
        self._api_key = options.api_key
        self._base_url_override = options.base_url_override
        self._timeout = options.timeout

    def _base_url(self) -> str:
        if self._base_url_override:
            return self._base_url_override.rstrip("/")
        return f"https://{self._tenant}.kintisoft.com/api/v1"

    def request(
        self,
        method: str,
        path: str,
        json: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        url = f"{self._base_url()}{path}"

        headers = {
            "x-api-key": self._api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

        try:
            response = requests.request(
                method=method.upper(),
                url=url,
                headers=headers,
                json=json,
                timeout=self._timeout,
            )
        except requests.Timeout as exc:
            raise KintiSoftError("Request timeout", status=408) from exc
        except requests.RequestException as exc:
            raise KintiSoftError(str(exc)) from exc

        try:
            data = response.json() if response.content else {}
        except ValueError:
            data = {"raw": response.text}

        if not response.ok:
            raise KintiSoftError(
                data.get("message") or f"Request failed with status {response.status_code}",
                status=response.status_code,
                details=data,
            )

        # asumimos respuesta JSON tipo dict
        if isinstance(data, dict):
            return data
        return {"data": data}
