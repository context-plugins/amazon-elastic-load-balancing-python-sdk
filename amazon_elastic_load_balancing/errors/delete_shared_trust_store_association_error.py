from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSharedTrustStoreAssociationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSharedTrustStoreAssociationError:
    def map(self, status_code: int, content: bytes) -> DeleteSharedTrustStoreAssociationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_shared_trust_store_association_error_mapper: Final[
    ErrorMapper[DeleteSharedTrustStoreAssociationErrorBody]
] = _DeleteSharedTrustStoreAssociationError()
