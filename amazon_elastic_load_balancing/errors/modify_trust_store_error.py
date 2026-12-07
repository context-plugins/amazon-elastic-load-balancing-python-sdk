from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyTrustStoreErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyTrustStoreError:
    def map(self, status_code: int, content: bytes) -> ModifyTrustStoreErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_trust_store_error_mapper: Final[ErrorMapper[ModifyTrustStoreErrorBody]] = _ModifyTrustStoreError()
