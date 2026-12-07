from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConfigureHealthCheckErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConfigureHealthCheckError:
    def map(self, status_code: int, content: bytes) -> ConfigureHealthCheckErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


configure_health_check_error_mapper: Final[ErrorMapper[ConfigureHealthCheckErrorBody]] = _ConfigureHealthCheckError()
