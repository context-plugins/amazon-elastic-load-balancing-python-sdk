from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddListenerCertificatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddListenerCertificatesError:
    def map(self, status_code: int, content: bytes) -> AddListenerCertificatesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_listener_certificates_error_mapper: Final[
    ErrorMapper[AddListenerCertificatesErrorBody]
] = _AddListenerCertificatesError()
