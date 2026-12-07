from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetRulePrioritiesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetRulePrioritiesError:
    def map(self, status_code: int, content: bytes) -> SetRulePrioritiesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_rule_priorities_error_mapper: Final[ErrorMapper[SetRulePrioritiesErrorBody]] = _SetRulePrioritiesError()
