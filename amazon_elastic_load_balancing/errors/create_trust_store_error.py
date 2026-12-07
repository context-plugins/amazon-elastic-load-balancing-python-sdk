from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateTrustStoreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateTrustStoreError:
    def map(self, status_code: int, content: bytes) -> CreateTrustStoreErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_trust_store_error_mapper: Final[ErrorMapper[CreateTrustStoreErrorBody]] = _CreateTrustStoreError()
