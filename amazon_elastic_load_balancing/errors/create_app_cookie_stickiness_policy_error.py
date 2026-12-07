from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAppCookieStickinessPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAppCookieStickinessPolicyError:
    def map(self, status_code: int, content: bytes) -> CreateAppCookieStickinessPolicyErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_app_cookie_stickiness_policy_error_mapper: Final[
    ErrorMapper[CreateAppCookieStickinessPolicyErrorBody]
] = _CreateAppCookieStickinessPolicyError()
