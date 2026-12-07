from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetTrustStoreRevocationContentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetTrustStoreRevocationContentError:
    def map(self, status_code: int, content: bytes) -> GetTrustStoreRevocationContentErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_trust_store_revocation_content_error_mapper: Final[
    ErrorMapper[GetTrustStoreRevocationContentErrorBody]
] = _GetTrustStoreRevocationContentError()
