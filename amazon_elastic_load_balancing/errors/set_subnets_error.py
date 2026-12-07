from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetSubnetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetSubnetsError:
    def map(self, status_code: int, content: bytes) -> SetSubnetsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_subnets_error_mapper: Final[ErrorMapper[SetSubnetsErrorBody]] = _SetSubnetsError()
