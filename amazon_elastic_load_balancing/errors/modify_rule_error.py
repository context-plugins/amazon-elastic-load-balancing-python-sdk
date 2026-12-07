from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyRuleError:
    def map(self, status_code: int, content: bytes) -> ModifyRuleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_rule_error_mapper: Final[ErrorMapper[ModifyRuleErrorBody]] = _ModifyRuleError()
