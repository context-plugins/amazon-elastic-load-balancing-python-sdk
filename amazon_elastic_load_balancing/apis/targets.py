from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.deregister_targets_error import DeregisterTargetsErrorBody, deregister_targets_error_mapper
from ..errors.describe_target_health2_error import DescribeTargetHealth2ErrorBody, describe_target_health2_error_mapper
from ..errors.register_targets_error import RegisterTargetsErrorBody, register_targets_error_mapper
from ..models.action_deregister_targets_request import (
    ActionDeregisterTargetsRequest,
    ActionDeregisterTargetsRequestDict,
)
from ..models.action_describe_target_health_request import (
    ActionDescribeTargetHealthRequest,
    ActionDescribeTargetHealthRequestDict,
)
from ..models.action_register_targets_request import ActionRegisterTargetsRequest, ActionRegisterTargetsRequestDict
from ..server.server import Server


class Targets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TargetsWithRawResponse(client, server, auth)

    def deregister_targets(
        self,
        body: ActionDeregisterTargetsRequest | ActionDeregisterTargetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters the specified targets from the specified target group. After the targets are deregistered, they
        no longer receive traffic from the load balancer. The load balancer stops sending requests to targets that are
        deregistering, but uses connection draining to ensure that in-flight traffic completes on the existing
        connections. This deregistration delay is configured by default but can be updated for each target group. For
        more information, see the following: Deregistration delay in the Application Load Balancers User Guide
        Deregistration delay in the Network Load Balancers User Guide Deregistration delay in the Gateway Load Balancers
        User Guide Note: If the specified target does not exist, the action returns successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidTargetException; TargetGroupNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deregister_targets(body, request_options=request_options))

    def describe_target_health2(
        self,
        body: ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the health of the specified targets or all of your targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: HealthUnavailableException InvalidTargetException; TargetGroupNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_target_health2(body, request_options=request_options))

    def register_targets(
        self,
        body: ActionRegisterTargetsRequest | ActionRegisterTargetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers the specified targets with the specified target group. If the target is an EC2 instance, it must be
        in the running state when you register it. By default, the load balancer routes requests to registered targets
        using the protocol and port for the target group. Alternatively, you can override the port for a target when you
        register it. You can register each EC2 instance or IP address with the same target group multiple times using
        different ports. For more information, see the following: Register targets for your Application Load Balancer
        Register targets for your Network Load Balancer Register targets for your Gateway Load Balancer

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidTargetException; TargetGroupNotFoundException; TooManyRegistrationsForTargetIdException;
                TooManyTargetsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.register_targets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TargetsWithRawResponse:
        return self._with_raw_response


class AsyncTargets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTargetsWithRawResponse(client, server, auth)

    async def deregister_targets(
        self,
        body: ActionDeregisterTargetsRequest | ActionDeregisterTargetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters the specified targets from the specified target group. After the targets are deregistered, they
        no longer receive traffic from the load balancer. The load balancer stops sending requests to targets that are
        deregistering, but uses connection draining to ensure that in-flight traffic completes on the existing
        connections. This deregistration delay is configured by default but can be updated for each target group. For
        more information, see the following: Deregistration delay in the Application Load Balancers User Guide
        Deregistration delay in the Network Load Balancers User Guide Deregistration delay in the Gateway Load Balancers
        User Guide Note: If the specified target does not exist, the action returns successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidTargetException; TargetGroupNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.deregister_targets(body, request_options=request_options))

    async def describe_target_health2(
        self,
        body: ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the health of the specified targets or all of your targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: HealthUnavailableException InvalidTargetException; TargetGroupNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_target_health2(body, request_options=request_options))

    async def register_targets(
        self,
        body: ActionRegisterTargetsRequest | ActionRegisterTargetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers the specified targets with the specified target group. If the target is an EC2 instance, it must be
        in the running state when you register it. By default, the load balancer routes requests to registered targets
        using the protocol and port for the target group. Alternatively, you can override the port for a target when you
        register it. You can register each EC2 instance or IP address with the same target group multiple times using
        different ports. For more information, see the following: Register targets for your Application Load Balancer
        Register targets for your Network Load Balancer Register targets for your Gateway Load Balancer

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidTargetException; TargetGroupNotFoundException; TooManyRegistrationsForTargetIdException;
                TooManyTargetsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.register_targets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTargetsWithRawResponse:
        return self._with_raw_response


class TargetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def deregister_targets(
        self,
        body: ActionDeregisterTargetsRequest | ActionDeregisterTargetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterTargetsErrorBody]:
        """Deregisters the specified targets from the specified target group. After the targets are deregistered, they
        no longer receive traffic from the load balancer. The load balancer stops sending requests to targets that are
        deregistering, but uses connection draining to ensure that in-flight traffic completes on the existing
        connections. This deregistration delay is configured by default but can be updated for each target group. For
        more information, see the following: Deregistration delay in the Application Load Balancers User Guide
        Deregistration delay in the Network Load Balancers User Guide Deregistration delay in the Gateway Load Balancers
        User Guide Note: If the specified target does not exist, the action returns successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeregisterTargets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeregisterTargetsRequest | ActionDeregisterTargetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_targets_error_mapper,
            request_options=request_options,
        )

    def describe_target_health2(
        self,
        body: ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTargetHealth2ErrorBody]:
        """Describes the health of the specified targets or all of your targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTargetHealth"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_target_health2_error_mapper,
            request_options=request_options,
        )

    def register_targets(
        self,
        body: ActionRegisterTargetsRequest | ActionRegisterTargetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterTargetsErrorBody]:
        """Registers the specified targets with the specified target group. If the target is an EC2 instance, it must be
        in the running state when you register it. By default, the load balancer routes requests to registered targets
        using the protocol and port for the target group. Alternatively, you can override the port for a target when you
        register it. You can register each EC2 instance or IP address with the same target group multiple times using
        different ports. For more information, see the following: Register targets for your Application Load Balancer
        Register targets for your Network Load Balancer Register targets for your Gateway Load Balancer

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterTargets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRegisterTargetsRequest | ActionRegisterTargetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_targets_error_mapper,
            request_options=request_options,
        )


class AsyncTargetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def deregister_targets(
        self,
        body: ActionDeregisterTargetsRequest | ActionDeregisterTargetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterTargetsErrorBody]:
        """Deregisters the specified targets from the specified target group. After the targets are deregistered, they
        no longer receive traffic from the load balancer. The load balancer stops sending requests to targets that are
        deregistering, but uses connection draining to ensure that in-flight traffic completes on the existing
        connections. This deregistration delay is configured by default but can be updated for each target group. For
        more information, see the following: Deregistration delay in the Application Load Balancers User Guide
        Deregistration delay in the Network Load Balancers User Guide Deregistration delay in the Gateway Load Balancers
        User Guide Note: If the specified target does not exist, the action returns successfully.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeregisterTargets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeregisterTargetsRequest | ActionDeregisterTargetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_targets_error_mapper,
            request_options=request_options,
        )

    async def describe_target_health2(
        self,
        body: ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTargetHealth2ErrorBody]:
        """Describes the health of the specified targets or all of your targets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTargetHealth"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_target_health2_error_mapper,
            request_options=request_options,
        )

    async def register_targets(
        self,
        body: ActionRegisterTargetsRequest | ActionRegisterTargetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterTargetsErrorBody]:
        """Registers the specified targets with the specified target group. If the target is an EC2 instance, it must be
        in the running state when you register it. By default, the load balancer routes requests to registered targets
        using the protocol and port for the target group. Alternatively, you can override the port for a target when you
        register it. You can register each EC2 instance or IP address with the same target group multiple times using
        different ports. For more information, see the following: Register targets for your Application Load Balancer
        Register targets for your Network Load Balancer Register targets for your Gateway Load Balancer

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterTargets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRegisterTargetsRequest | ActionRegisterTargetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_targets_error_mapper,
            request_options=request_options,
        )
