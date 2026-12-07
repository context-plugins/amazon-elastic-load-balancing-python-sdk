from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveTrustStoreRevocationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveTrustStoreRevocationsError:
    def map(self, status_code: int, content: bytes) -> RemoveTrustStoreRevocationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_trust_store_revocations_error_mapper: Final[
    ErrorMapper[RemoveTrustStoreRevocationsErrorBody]
] = _RemoveTrustStoreRevocationsError()
