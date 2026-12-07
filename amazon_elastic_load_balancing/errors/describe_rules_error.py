from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRulesError:
    def map(self, status_code: int, content: bytes) -> DescribeRulesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_rules_error_mapper: Final[ErrorMapper[DescribeRulesErrorBody]] = _DescribeRulesError()
