from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeSslPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeSslPoliciesError:
    def map(self, status_code: int, content: bytes) -> DescribeSslPoliciesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_ssl_policies_error_mapper: Final[ErrorMapper[DescribeSslPoliciesErrorBody]] = _DescribeSslPoliciesError()
