# kintisoft_sdk/__init__.py

from .client import KintiSoftClient
from .exceptions import KintiSoftError
from .prospects import (
    ProspectsModule,
    CreateProspectPayload,
    CreateProspectResponse,
)

__all__ = [
    "KintiSoftClient",
    "KintiSoftError",
    "ProspectsModule",
    "CreateProspectPayload",
    "CreateProspectResponse",
]
