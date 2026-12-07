from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeCapacityReservationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeCapacityReservationError:
    def map(self, status_code: int, content: bytes) -> DescribeCapacityReservationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_capacity_reservation_error_mapper: Final[
    ErrorMapper[DescribeCapacityReservationErrorBody]
] = _DescribeCapacityReservationError()
