from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTrustStoreRevocationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTrustStoreRevocationsError:
    def map(self, status_code: int, content: bytes) -> DescribeTrustStoreRevocationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_trust_store_revocations_error_mapper: Final[
    ErrorMapper[DescribeTrustStoreRevocationsErrorBody]
] = _DescribeTrustStoreRevocationsError()
