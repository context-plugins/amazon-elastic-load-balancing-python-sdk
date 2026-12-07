from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.listener_certificate import AsyncListenerCertificate
from .apis.listeners import AsyncListeners
from .apis.load_balancer_policy import AsyncLoadBalancerPolicy
from .apis.load_balancers import AsyncLoadBalancers
from .apis.operations import AsyncOperations
from .apis.rules import AsyncRules
from .apis.tag_api import AsyncTagApi
from .apis.target_groups import AsyncTargetGroups
from .apis.targets import AsyncTargets
from .apis.trust_store_api import AsyncTrustStoreApi
from .apis.trust_store_revocation_api import AsyncTrustStoreRevocationApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonElasticLoadBalancingClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonElasticLoadBalancingClient(BaseAmazonElasticLoadBalancingClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def listener_certificate(self) -> AsyncListenerCertificate:
        return AsyncListenerCertificate(self._raw_client, self._server, self._auth)

    @cached_property
    def listeners(self) -> AsyncListeners:
        return AsyncListeners(self._raw_client, self._server, self._auth)

    @cached_property
    def load_balancer_policy(self) -> AsyncLoadBalancerPolicy:
        return AsyncLoadBalancerPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def load_balancers(self) -> AsyncLoadBalancers:
        return AsyncLoadBalancers(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> AsyncRules:
        return AsyncRules(self._raw_client, self._server, self._auth)

    @cached_property
    def tag_api(self) -> AsyncTagApi:
        return AsyncTagApi(self._raw_client, self._server, self._auth)

    @cached_property
    def target_groups(self) -> AsyncTargetGroups:
        return AsyncTargetGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def targets(self) -> AsyncTargets:
        return AsyncTargets(self._raw_client, self._server, self._auth)

    @cached_property
    def trust_store_api(self) -> AsyncTrustStoreApi:
        return AsyncTrustStoreApi(self._raw_client, self._server, self._auth)

    @cached_property
    def trust_store_revocation_api(self) -> AsyncTrustStoreRevocationApi:
        return AsyncTrustStoreRevocationApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonElasticLoadBalancingClient
