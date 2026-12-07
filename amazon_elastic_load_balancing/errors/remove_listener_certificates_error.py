from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveListenerCertificatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveListenerCertificatesError:
    def map(self, status_code: int, content: bytes) -> RemoveListenerCertificatesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_listener_certificates_error_mapper: Final[
    ErrorMapper[RemoveListenerCertificatesErrorBody]
] = _RemoveListenerCertificatesError()
