from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetLoadBalancerListenerSslCertificateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetLoadBalancerListenerSslCertificateError:
    def map(self, status_code: int, content: bytes) -> SetLoadBalancerListenerSslCertificateErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_load_balancer_listener_ssl_certificate_error_mapper: Final[
    ErrorMapper[SetLoadBalancerListenerSslCertificateErrorBody]
] = _SetLoadBalancerListenerSslCertificateError()
