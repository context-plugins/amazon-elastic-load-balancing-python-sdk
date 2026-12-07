from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTrustStoreAssociationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTrustStoreAssociationsError:
    def map(self, status_code: int, content: bytes) -> DescribeTrustStoreAssociationsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_trust_store_associations_error_mapper: Final[
    ErrorMapper[DescribeTrustStoreAssociationsErrorBody]
] = _DescribeTrustStoreAssociationsError()
