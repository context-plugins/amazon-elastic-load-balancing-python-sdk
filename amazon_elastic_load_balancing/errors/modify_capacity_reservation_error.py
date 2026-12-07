from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyCapacityReservationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyCapacityReservationError:
    def map(self, status_code: int, content: bytes) -> ModifyCapacityReservationErrorBody:
        match status_code:
            case 400 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_capacity_reservation_error_mapper: Final[
    ErrorMapper[ModifyCapacityReservationErrorBody]
] = _ModifyCapacityReservationError()
