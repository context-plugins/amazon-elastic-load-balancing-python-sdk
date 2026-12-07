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
from ..errors.attach_load_balancer_to_subnets_error import (
    AttachLoadBalancerToSubnetsErrorBody,
    attach_load_balancer_to_subnets_error_mapper,
)
from ..errors.create_load_balancer_error import CreateLoadBalancerErrorBody, create_load_balancer_error_mapper
from ..errors.delete_load_balancer_error import DeleteLoadBalancerErrorBody, delete_load_balancer_error_mapper
from ..errors.describe_load_balancers_error import DescribeLoadBalancersErrorBody, describe_load_balancers_error_mapper
from ..errors.detach_load_balancer_from_subnets_error import (
    DetachLoadBalancerFromSubnetsErrorBody,
    detach_load_balancer_from_subnets_error_mapper,
)
from ..errors.modify_load_balancer_attributes_error import (
    ModifyLoadBalancerAttributesErrorBody,
    modify_load_balancer_attributes_error_mapper,
)
from ..models.action_attach_load_balancer_to_subnets_request import (
    ActionAttachLoadBalancerToSubnetsRequest,
    ActionAttachLoadBalancerToSubnetsRequestDict,
)
from ..models.action_create_load_balancer_request import (
    ActionCreateLoadBalancerRequest,
    ActionCreateLoadBalancerRequestDict,
)
from ..models.action_delete_load_balancer_request import (
    ActionDeleteLoadBalancerRequest,
    ActionDeleteLoadBalancerRequestDict,
)
from ..models.action_describe_load_balancers_request import (
    ActionDescribeLoadBalancersRequest,
    ActionDescribeLoadBalancersRequestDict,
)
from ..models.action_detach_load_balancer_from_subnets_request import (
    ActionDetachLoadBalancerFromSubnetsRequest,
    ActionDetachLoadBalancerFromSubnetsRequestDict,
)
from ..models.action_modify_load_balancer_attributes_request import (
    ActionModifyLoadBalancerAttributesRequest,
    ActionModifyLoadBalancerAttributesRequestDict,
)
from ..server.server import Server


class LoadBalancers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LoadBalancersWithRawResponse(client, server, auth)

    def attach_load_balancer_to_subnets(
        self,
        body: ActionAttachLoadBalancerToSubnetsRequest | ActionAttachLoadBalancerToSubnetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more subnets to the set of configured subnets for the specified load balancer. The load balancer
        evenly distributes requests across all registered subnets. For more information, see Add or Remove Subnets for
        Your Load Balancer in a VPC in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; InvalidSubnetException; SubnetNotFoundException
                InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attach_load_balancer_to_subnets(body, request_options=request_options))

    def create_load_balancer(
        self,
        body: ActionCreateLoadBalancerRequest | ActionCreateLoadBalancerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. For more information,
        see the following: Application Load Balancers Network Load Balancers Gateway Load Balancers This operation is
        idempotent, which means that it completes at most one time. If you attempt to create multiple load balancers
        with the same settings, each call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AllocationIdNotFoundException; AvailabilityZoneNotSupportedException;
                DuplicateLoadBalancerNameException; DuplicateTagKeysException; InvalidConfigurationRequestException;
                InvalidSchemeException; InvalidSecurityGroupException; InvalidSubnetException;
                OperationNotPermittedException; ResourceInUseException; SubnetNotFoundException;
                TooManyLoadBalancersException; TooManyTagsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_load_balancer(body, request_options=request_options))

    def delete_load_balancer(
        self,
        body: ActionDeleteLoadBalancerRequest | ActionDeleteLoadBalancerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. Deleting a
        load balancer also deletes its listeners. You can't delete a load balancer if deletion protection is enabled. If
        the load balancer does not exist or has already been deleted, the call succeeds. Deleting a load balancer does
        not affect its registered targets. For example, your EC2 instances continue to run and are still registered to
        their target groups. If you no longer need these EC2 instances, you can stop or terminate them.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException; OperationNotPermittedException; ResourceInUseException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_load_balancer(body, request_options=request_options))

    def describe_load_balancers(
        self,
        body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified load balancers or all of your load balancers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_load_balancers(body, request_options=request_options))

    def detach_load_balancer_from_subnets(
        self,
        body: ActionDetachLoadBalancerFromSubnetsRequest | ActionDetachLoadBalancerFromSubnetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified subnets from the set of configured subnets for the load balancer. After a subnet is
        removed, all EC2 instances registered with the load balancer in the removed subnet go into the OutOfService
        state. Then, the load balancer balances the traffic among the remaining routable subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_load_balancer_from_subnets(body, request_options=request_options))

    def modify_load_balancer_attributes(
        self,
        body: ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attributes of the specified Application Load Balancer, Network Load Balancer, or
        Gateway Load Balancer. If any of the specified attributes can't be modified as requested, the call fails. Any
        existing attributes that you do not modify retain their current values.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; LoadBalancerNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_load_balancer_attributes(body, request_options=request_options))

    @property
    def with_raw_response(self) -> LoadBalancersWithRawResponse:
        return self._with_raw_response


class AsyncLoadBalancers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLoadBalancersWithRawResponse(client, server, auth)

    async def attach_load_balancer_to_subnets(
        self,
        body: ActionAttachLoadBalancerToSubnetsRequest | ActionAttachLoadBalancerToSubnetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more subnets to the set of configured subnets for the specified load balancer. The load balancer
        evenly distributes requests across all registered subnets. For more information, see Add or Remove Subnets for
        Your Load Balancer in a VPC in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; InvalidSubnetException; SubnetNotFoundException
                InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.attach_load_balancer_to_subnets(body, request_options=request_options)
        )

    async def create_load_balancer(
        self,
        body: ActionCreateLoadBalancerRequest | ActionCreateLoadBalancerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. For more information,
        see the following: Application Load Balancers Network Load Balancers Gateway Load Balancers This operation is
        idempotent, which means that it completes at most one time. If you attempt to create multiple load balancers
        with the same settings, each call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AllocationIdNotFoundException; AvailabilityZoneNotSupportedException;
                DuplicateLoadBalancerNameException; DuplicateTagKeysException; InvalidConfigurationRequestException;
                InvalidSchemeException; InvalidSecurityGroupException; InvalidSubnetException;
                OperationNotPermittedException; ResourceInUseException; SubnetNotFoundException;
                TooManyLoadBalancersException; TooManyTagsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_load_balancer(body, request_options=request_options))

    async def delete_load_balancer(
        self,
        body: ActionDeleteLoadBalancerRequest | ActionDeleteLoadBalancerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. Deleting a
        load balancer also deletes its listeners. You can't delete a load balancer if deletion protection is enabled. If
        the load balancer does not exist or has already been deleted, the call succeeds. Deleting a load balancer does
        not affect its registered targets. For example, your EC2 instances continue to run and are still registered to
        their target groups. If you no longer need these EC2 instances, you can stop or terminate them.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException; OperationNotPermittedException; ResourceInUseException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_load_balancer(body, request_options=request_options))

    async def describe_load_balancers(
        self,
        body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified load balancers or all of your load balancers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_load_balancers(body, request_options=request_options))

    async def detach_load_balancer_from_subnets(
        self,
        body: ActionDetachLoadBalancerFromSubnetsRequest | ActionDetachLoadBalancerFromSubnetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified subnets from the set of configured subnets for the load balancer. After a subnet is
        removed, all EC2 instances registered with the load balancer in the removed subnet go into the OutOfService
        state. Then, the load balancer balances the traffic among the remaining routable subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.detach_load_balancer_from_subnets(body, request_options=request_options)
        )

    async def modify_load_balancer_attributes(
        self,
        body: ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attributes of the specified Application Load Balancer, Network Load Balancer, or
        Gateway Load Balancer. If any of the specified attributes can't be modified as requested, the call fails. Any
        existing attributes that you do not modify retain their current values.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; LoadBalancerNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_load_balancer_attributes(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncLoadBalancersWithRawResponse:
        return self._with_raw_response


class LoadBalancersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_load_balancer_to_subnets(
        self,
        body: ActionAttachLoadBalancerToSubnetsRequest | ActionAttachLoadBalancerToSubnetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachLoadBalancerToSubnetsErrorBody]:
        """Adds one or more subnets to the set of configured subnets for the specified load balancer. The load balancer
        evenly distributes requests across all registered subnets. For more information, see Add or Remove Subnets for
        Your Load Balancer in a VPC in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachLoadBalancerToSubnets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachLoadBalancerToSubnetsRequest | ActionAttachLoadBalancerToSubnetsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_load_balancer_to_subnets_error_mapper,
            request_options=request_options,
        )

    def create_load_balancer(
        self,
        body: ActionCreateLoadBalancerRequest | ActionCreateLoadBalancerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoadBalancerErrorBody]:
        """Creates an Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. For more information,
        see the following: Application Load Balancers Network Load Balancers Gateway Load Balancers This operation is
        idempotent, which means that it completes at most one time. If you attempt to create multiple load balancers
        with the same settings, each call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateLoadBalancerRequest | ActionCreateLoadBalancerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_load_balancer_error_mapper,
            request_options=request_options,
        )

    def delete_load_balancer(
        self,
        body: ActionDeleteLoadBalancerRequest | ActionDeleteLoadBalancerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoadBalancerErrorBody]:
        """Deletes the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. Deleting a
        load balancer also deletes its listeners. You can't delete a load balancer if deletion protection is enabled. If
        the load balancer does not exist or has already been deleted, the call succeeds. Deleting a load balancer does
        not affect its registered targets. For example, your EC2 instances continue to run and are still registered to
        their target groups. If you no longer need these EC2 instances, you can stop or terminate them.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteLoadBalancerRequest | ActionDeleteLoadBalancerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_load_balancer_error_mapper,
            request_options=request_options,
        )

    def describe_load_balancers(
        self,
        body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancersErrorBody]:
        """Describes the specified load balancers or all of your load balancers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_load_balancers_error_mapper,
            request_options=request_options,
        )

    def detach_load_balancer_from_subnets(
        self,
        body: ActionDetachLoadBalancerFromSubnetsRequest | ActionDetachLoadBalancerFromSubnetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachLoadBalancerFromSubnetsErrorBody]:
        """Removes the specified subnets from the set of configured subnets for the load balancer. After a subnet is
        removed, all EC2 instances registered with the load balancer in the removed subnet go into the OutOfService
        state. Then, the load balancer balances the traffic among the remaining routable subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachLoadBalancerFromSubnets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachLoadBalancerFromSubnetsRequest | ActionDetachLoadBalancerFromSubnetsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_load_balancer_from_subnets_error_mapper,
            request_options=request_options,
        )

    def modify_load_balancer_attributes(
        self,
        body: ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyLoadBalancerAttributesErrorBody]:
        """Modifies the specified attributes of the specified Application Load Balancer, Network Load Balancer, or
        Gateway Load Balancer. If any of the specified attributes can't be modified as requested, the call fails. Any
        existing attributes that you do not modify retain their current values.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyLoadBalancerAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_load_balancer_attributes_error_mapper,
            request_options=request_options,
        )


class AsyncLoadBalancersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_load_balancer_to_subnets(
        self,
        body: ActionAttachLoadBalancerToSubnetsRequest | ActionAttachLoadBalancerToSubnetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachLoadBalancerToSubnetsErrorBody]:
        """Adds one or more subnets to the set of configured subnets for the specified load balancer. The load balancer
        evenly distributes requests across all registered subnets. For more information, see Add or Remove Subnets for
        Your Load Balancer in a VPC in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachLoadBalancerToSubnets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAttachLoadBalancerToSubnetsRequest | ActionAttachLoadBalancerToSubnetsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_load_balancer_to_subnets_error_mapper,
            request_options=request_options,
        )

    async def create_load_balancer(
        self,
        body: ActionCreateLoadBalancerRequest | ActionCreateLoadBalancerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoadBalancerErrorBody]:
        """Creates an Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. For more information,
        see the following: Application Load Balancers Network Load Balancers Gateway Load Balancers This operation is
        idempotent, which means that it completes at most one time. If you attempt to create multiple load balancers
        with the same settings, each call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateLoadBalancerRequest | ActionCreateLoadBalancerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def delete_load_balancer(
        self,
        body: ActionDeleteLoadBalancerRequest | ActionDeleteLoadBalancerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoadBalancerErrorBody]:
        """Deletes the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. Deleting a
        load balancer also deletes its listeners. You can't delete a load balancer if deletion protection is enabled. If
        the load balancer does not exist or has already been deleted, the call succeeds. Deleting a load balancer does
        not affect its registered targets. For example, your EC2 instances continue to run and are still registered to
        their target groups. If you no longer need these EC2 instances, you can stop or terminate them.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteLoadBalancerRequest | ActionDeleteLoadBalancerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def describe_load_balancers(
        self,
        body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancersErrorBody]:
        """Describes the specified load balancers or all of your load balancers.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_load_balancers_error_mapper,
            request_options=request_options,
        )

    async def detach_load_balancer_from_subnets(
        self,
        body: ActionDetachLoadBalancerFromSubnetsRequest | ActionDetachLoadBalancerFromSubnetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachLoadBalancerFromSubnetsErrorBody]:
        """Removes the specified subnets from the set of configured subnets for the load balancer. After a subnet is
        removed, all EC2 instances registered with the load balancer in the removed subnet go into the OutOfService
        state. Then, the load balancer balances the traffic among the remaining routable subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachLoadBalancerFromSubnets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDetachLoadBalancerFromSubnetsRequest | ActionDetachLoadBalancerFromSubnetsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_load_balancer_from_subnets_error_mapper,
            request_options=request_options,
        )

    async def modify_load_balancer_attributes(
        self,
        body: ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyLoadBalancerAttributesErrorBody]:
        """Modifies the specified attributes of the specified Application Load Balancer, Network Load Balancer, or
        Gateway Load Balancer. If any of the specified attributes can't be modified as requested, the call fails. Any
        existing attributes that you do not modify retain their current values.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyLoadBalancerAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_load_balancer_attributes_error_mapper,
            request_options=request_options,
        )
