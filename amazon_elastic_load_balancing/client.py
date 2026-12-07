from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.listener_certificate import ListenerCertificate
from .apis.listeners import Listeners
from .apis.load_balancer_policy import LoadBalancerPolicy
from .apis.load_balancers import LoadBalancers
from .apis.operations import Operations
from .apis.rules import Rules
from .apis.tag_api import TagApi
from .apis.target_groups import TargetGroups
from .apis.targets import Targets
from .apis.trust_store_api import TrustStoreApi
from .apis.trust_store_revocation_api import TrustStoreRevocationApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonElasticLoadBalancingClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonElasticLoadBalancingClient(BaseAmazonElasticLoadBalancingClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonElasticLoadBalancingClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_ELASTIC_LOAD_BALANCING_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def listener_certificate(self) -> ListenerCertificate:
        return ListenerCertificate(self._raw_client, self._server, self._auth)

    @cached_property
    def listeners(self) -> Listeners:
        return Listeners(self._raw_client, self._server, self._auth)

    @cached_property
    def load_balancer_policy(self) -> LoadBalancerPolicy:
        return LoadBalancerPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def load_balancers(self) -> LoadBalancers:
        return LoadBalancers(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> Rules:
        return Rules(self._raw_client, self._server, self._auth)

    @cached_property
    def tag_api(self) -> TagApi:
        return TagApi(self._raw_client, self._server, self._auth)

    @cached_property
    def target_groups(self) -> TargetGroups:
        return TargetGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def targets(self) -> Targets:
        return Targets(self._raw_client, self._server, self._auth)

    @cached_property
    def trust_store_api(self) -> TrustStoreApi:
        return TrustStoreApi(self._raw_client, self._server, self._auth)

    @cached_property
    def trust_store_revocation_api(self) -> TrustStoreRevocationApi:
        return TrustStoreRevocationApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonElasticLoadBalancingClient
