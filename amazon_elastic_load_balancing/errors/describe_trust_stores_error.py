from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeTrustStoresErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeTrustStoresError:
    def map(self, status_code: int, content: bytes) -> DescribeTrustStoresErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_trust_stores_error_mapper: Final[ErrorMapper[DescribeTrustStoresErrorBody]] = _DescribeTrustStoresError()
