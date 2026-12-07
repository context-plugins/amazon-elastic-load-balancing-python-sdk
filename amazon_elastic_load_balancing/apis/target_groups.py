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
from ..errors.create_target_group_error import CreateTargetGroupErrorBody, create_target_group_error_mapper
from ..errors.delete_target_group_error import DeleteTargetGroupErrorBody, delete_target_group_error_mapper
from ..errors.describe_target_groups_error import DescribeTargetGroupsErrorBody, describe_target_groups_error_mapper
from ..errors.modify_target_group_error import ModifyTargetGroupErrorBody, modify_target_group_error_mapper
from ..models.action_create_target_group_request import (
    ActionCreateTargetGroupRequest,
    ActionCreateTargetGroupRequestDict,
)
from ..models.action_delete_target_group_request import (
    ActionDeleteTargetGroupRequest,
    ActionDeleteTargetGroupRequestDict,
)
from ..models.action_describe_target_groups_request import (
    ActionDescribeTargetGroupsRequest,
    ActionDescribeTargetGroupsRequestDict,
)
from ..models.action_modify_target_group_request import (
    ActionModifyTargetGroupRequest,
    ActionModifyTargetGroupRequestDict,
)
from ..server.server import Server


class TargetGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TargetGroupsWithRawResponse(client, server, auth)

    def create_target_group(
        self,
        body: ActionCreateTargetGroupRequest | ActionCreateTargetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a target group. For more information, see the following: Target groups for your Application Load
        Balancers Target groups for your Network Load Balancers Target groups for your Gateway Load Balancers This
        operation is idempotent, which means that it completes at most one time. If you attempt to create multiple
        target groups with the same settings, each call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateTargetGroupNameException; InvalidConfigurationRequestException; TooManyTagsException;
                TooManyTargetGroupsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_target_group(body, request_options=request_options))

    def delete_target_group(
        self,
        body: ActionDeleteTargetGroupRequest | ActionDeleteTargetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified target group. You can delete a target group if it is not referenced by any actions.
        Deleting a target group also deletes any associated health checks. Deleting a target group does not affect its
        registered targets. For example, any EC2 instances continue to run until you stop or terminate them.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_target_group(body, request_options=request_options))

    def describe_target_groups(
        self,
        body: ActionDescribeTargetGroupsRequest | ActionDescribeTargetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified target groups or all of your target groups. By default, all target groups are
        described. Alternatively, you can specify one of the following to filter the results: the ARN of the load
        balancer, the names of one or more target groups, or the ARNs of one or more target groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException; TargetGroupNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_target_groups(body, request_options=request_options))

    def modify_target_group(
        self,
        body: ActionModifyTargetGroupRequest | ActionModifyTargetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the health checks used when evaluating the health state of the targets in the specified target
        group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; TargetGroupNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_target_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TargetGroupsWithRawResponse:
        return self._with_raw_response


class AsyncTargetGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTargetGroupsWithRawResponse(client, server, auth)

    async def create_target_group(
        self,
        body: ActionCreateTargetGroupRequest | ActionCreateTargetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a target group. For more information, see the following: Target groups for your Application Load
        Balancers Target groups for your Network Load Balancers Target groups for your Gateway Load Balancers This
        operation is idempotent, which means that it completes at most one time. If you attempt to create multiple
        target groups with the same settings, each call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateTargetGroupNameException; InvalidConfigurationRequestException; TooManyTagsException;
                TooManyTargetGroupsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_target_group(body, request_options=request_options))

    async def delete_target_group(
        self,
        body: ActionDeleteTargetGroupRequest | ActionDeleteTargetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified target group. You can delete a target group if it is not referenced by any actions.
        Deleting a target group also deletes any associated health checks. Deleting a target group does not affect its
        registered targets. For example, any EC2 instances continue to run until you stop or terminate them.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_target_group(body, request_options=request_options))

    async def describe_target_groups(
        self,
        body: ActionDescribeTargetGroupsRequest | ActionDescribeTargetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified target groups or all of your target groups. By default, all target groups are
        described. Alternatively, you can specify one of the following to filter the results: the ARN of the load
        balancer, the names of one or more target groups, or the ARNs of one or more target groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException; TargetGroupNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_target_groups(body, request_options=request_options))

    async def modify_target_group(
        self,
        body: ActionModifyTargetGroupRequest | ActionModifyTargetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the health checks used when evaluating the health state of the targets in the specified target
        group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; TargetGroupNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_target_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTargetGroupsWithRawResponse:
        return self._with_raw_response


class TargetGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_target_group(
        self,
        body: ActionCreateTargetGroupRequest | ActionCreateTargetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTargetGroupErrorBody]:
        """Creates a target group. For more information, see the following: Target groups for your Application Load
        Balancers Target groups for your Network Load Balancers Target groups for your Gateway Load Balancers This
        operation is idempotent, which means that it completes at most one time. If you attempt to create multiple
        target groups with the same settings, each call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTargetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateTargetGroupRequest | ActionCreateTargetGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_target_group_error_mapper,
            request_options=request_options,
        )

    def delete_target_group(
        self,
        body: ActionDeleteTargetGroupRequest | ActionDeleteTargetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTargetGroupErrorBody]:
        """Deletes the specified target group. You can delete a target group if it is not referenced by any actions.
        Deleting a target group also deletes any associated health checks. Deleting a target group does not affect its
        registered targets. For example, any EC2 instances continue to run until you stop or terminate them.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTargetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteTargetGroupRequest | ActionDeleteTargetGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_target_group_error_mapper,
            request_options=request_options,
        )

    def describe_target_groups(
        self,
        body: ActionDescribeTargetGroupsRequest | ActionDescribeTargetGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTargetGroupsErrorBody]:
        """Describes the specified target groups or all of your target groups. By default, all target groups are
        described. Alternatively, you can specify one of the following to filter the results: the ARN of the load
        balancer, the names of one or more target groups, or the ARNs of one or more target groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTargetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTargetGroupsRequest | ActionDescribeTargetGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_target_groups_error_mapper,
            request_options=request_options,
        )

    def modify_target_group(
        self,
        body: ActionModifyTargetGroupRequest | ActionModifyTargetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyTargetGroupErrorBody]:
        """Modifies the health checks used when evaluating the health state of the targets in the specified target
        group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTargetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyTargetGroupRequest | ActionModifyTargetGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_target_group_error_mapper,
            request_options=request_options,
        )


class AsyncTargetGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_target_group(
        self,
        body: ActionCreateTargetGroupRequest | ActionCreateTargetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTargetGroupErrorBody]:
        """Creates a target group. For more information, see the following: Target groups for your Application Load
        Balancers Target groups for your Network Load Balancers Target groups for your Gateway Load Balancers This
        operation is idempotent, which means that it completes at most one time. If you attempt to create multiple
        target groups with the same settings, each call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTargetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateTargetGroupRequest | ActionCreateTargetGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_target_group_error_mapper,
            request_options=request_options,
        )

    async def delete_target_group(
        self,
        body: ActionDeleteTargetGroupRequest | ActionDeleteTargetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTargetGroupErrorBody]:
        """Deletes the specified target group. You can delete a target group if it is not referenced by any actions.
        Deleting a target group also deletes any associated health checks. Deleting a target group does not affect its
        registered targets. For example, any EC2 instances continue to run until you stop or terminate them.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTargetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteTargetGroupRequest | ActionDeleteTargetGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_target_group_error_mapper,
            request_options=request_options,
        )

    async def describe_target_groups(
        self,
        body: ActionDescribeTargetGroupsRequest | ActionDescribeTargetGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTargetGroupsErrorBody]:
        """Describes the specified target groups or all of your target groups. By default, all target groups are
        described. Alternatively, you can specify one of the following to filter the results: the ARN of the load
        balancer, the names of one or more target groups, or the ARNs of one or more target groups.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTargetGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTargetGroupsRequest | ActionDescribeTargetGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_target_groups_error_mapper,
            request_options=request_options,
        )

    async def modify_target_group(
        self,
        body: ActionModifyTargetGroupRequest | ActionModifyTargetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyTargetGroupErrorBody]:
        """Modifies the health checks used when evaluating the health state of the targets in the specified target
        group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTargetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyTargetGroupRequest | ActionModifyTargetGroupRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_target_group_error_mapper,
            request_options=request_options,
        )
