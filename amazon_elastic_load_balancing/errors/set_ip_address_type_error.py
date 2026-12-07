from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetIpAddressTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetIpAddressTypeError:
    def map(self, status_code: int, content: bytes) -> SetIpAddressTypeErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_ip_address_type_error_mapper: Final[ErrorMapper[SetIpAddressTypeErrorBody]] = _SetIpAddressTypeError()
