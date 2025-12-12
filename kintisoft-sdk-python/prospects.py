# kintisoft_sdk/prospects.py

from __future__ import annotations

from typing import Any, Dict, TypedDict, Optional

from .http_client import HttpClient


class CreateProspectPayload(TypedDict, total=False):
    contact_name: str
    email: Optional[str]
    phone: Optional[str]
    accept_ads: Optional[bool]
    dni: Optional[str]
    comment: Optional[str]
    # puedes agregar más campos opcionales si tu API los acepta


class CreateProspectResponse(TypedDict, total=False):
    message: str
    # puedes documentar aquí más campos si tu API los devuelve:
    # id: int
    # created_at: str
    # etc.


class ProspectsModule:
    def __init__(self, http_client: HttpClient) -> None:
        self._http = http_client

    def create(self, payload: CreateProspectPayload) -> CreateProspectResponse:
        """
        Crea un nuevo prospecto en el tenant.

        Equivale a: POST /api/v1/persons/prospects
        """
        data: Dict[str, Any] = dict(payload)
        response = self._http.request(
            method="POST",
            path="/persons/prospects",
            json=data,
        )
        # asumimos que la API devuelve al menos {"message": "..."}
        return response  # type: ignore[return-value]
