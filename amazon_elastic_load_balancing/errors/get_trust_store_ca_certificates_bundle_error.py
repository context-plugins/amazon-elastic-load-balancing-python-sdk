from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTrustStoreCaCertificatesBundleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTrustStoreCaCertificatesBundleError:
    def map(self, status_code: int, content: bytes) -> GetTrustStoreCaCertificatesBundleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_trust_store_ca_certificates_bundle_error_mapper: Final[
    ErrorMapper[GetTrustStoreCaCertificatesBundleErrorBody]
] = _GetTrustStoreCaCertificatesBundleError()
