from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyIpPoolsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyIpPoolsError:
    def map(self, status_code: int, content: bytes) -> ModifyIpPoolsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_ip_pools_error_mapper: Final[ErrorMapper[ModifyIpPoolsErrorBody]] = _ModifyIpPoolsError()
