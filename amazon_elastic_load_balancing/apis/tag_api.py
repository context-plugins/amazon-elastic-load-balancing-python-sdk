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
from ..errors.add_tags_error import AddTagsErrorBody, add_tags_error_mapper
from ..errors.describe_tags_error import DescribeTagsErrorBody, describe_tags_error_mapper
from ..errors.remove_tags_error import RemoveTagsErrorBody, remove_tags_error_mapper
from ..models.action_add_tags_request import ActionAddTagsRequest, ActionAddTagsRequestDict
from ..models.action_describe_tags_request import ActionDescribeTagsRequest, ActionDescribeTagsRequestDict
from ..models.action_remove_tags_request import ActionRemoveTagsRequest, ActionRemoveTagsRequestDict
from ..server.server import Server


class TagApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagApiWithRawResponse(client, server, auth)

    def add_tags(
        self,
        body: ActionAddTagsRequest | ActionAddTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified tags to the specified Elastic Load Balancing resource. You can tag your Application Load
        Balancers, Network Load Balancers, Gateway Load Balancers, target groups, trust stores, listeners, and rules.
        Each tag consists of a key and an optional value. If a resource already has a tag with the same key, AddTags
        updates its value.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateTagKeysException; ListenerNotFoundException; LoadBalancerNotFoundException;
                RuleNotFoundException; TargetGroupNotFoundException; TooManyTagsException; TrustStoreNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_tags(body, request_options=request_options))

    def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the tags for the specified Elastic Load Balancing resources. You can describe the tags for one or
        more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups, listeners, or
        rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; LoadBalancerNotFoundException; RuleNotFoundException;
                TargetGroupNotFoundException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_tags(body, request_options=request_options))

    def remove_tags(
        self,
        body: ActionRemoveTagsRequest | ActionRemoveTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the specified Elastic Load Balancing resources. You can remove the tags for
        one or more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups,
        listeners, or rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; LoadBalancerNotFoundException; RuleNotFoundException;
                TargetGroupNotFoundException; TooManyTagsException; TrustStoreNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TagApiWithRawResponse:
        return self._with_raw_response


class AsyncTagApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagApiWithRawResponse(client, server, auth)

    async def add_tags(
        self,
        body: ActionAddTagsRequest | ActionAddTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified tags to the specified Elastic Load Balancing resource. You can tag your Application Load
        Balancers, Network Load Balancers, Gateway Load Balancers, target groups, trust stores, listeners, and rules.
        Each tag consists of a key and an optional value. If a resource already has a tag with the same key, AddTags
        updates its value.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateTagKeysException; ListenerNotFoundException; LoadBalancerNotFoundException;
                RuleNotFoundException; TargetGroupNotFoundException; TooManyTagsException; TrustStoreNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags(body, request_options=request_options))

    async def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the tags for the specified Elastic Load Balancing resources. You can describe the tags for one or
        more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups, listeners, or
        rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; LoadBalancerNotFoundException; RuleNotFoundException;
                TargetGroupNotFoundException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_tags(body, request_options=request_options))

    async def remove_tags(
        self,
        body: ActionRemoveTagsRequest | ActionRemoveTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the specified Elastic Load Balancing resources. You can remove the tags for
        one or more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups,
        listeners, or rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; LoadBalancerNotFoundException; RuleNotFoundException;
                TargetGroupNotFoundException; TooManyTagsException; TrustStoreNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.remove_tags(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTagApiWithRawResponse:
        return self._with_raw_response


class TagApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags(
        self,
        body: ActionAddTagsRequest | ActionAddTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsErrorBody]:
        """Adds the specified tags to the specified Elastic Load Balancing resource. You can tag your Application Load
        Balancers, Network Load Balancers, Gateway Load Balancers, target groups, trust stores, listeners, and rules.
        Each tag consists of a key and an optional value. If a resource already has a tag with the same key, AddTags
        updates its value.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAddTagsRequest | ActionAddTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_error_mapper,
            request_options=request_options,
        )

    def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTagsErrorBody]:
        """Describes the tags for the specified Elastic Load Balancing resources. You can describe the tags for one or
        more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups, listeners, or
        rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeTagsRequest | ActionDescribeTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_tags_error_mapper,
            request_options=request_options,
        )

    def remove_tags(
        self,
        body: ActionRemoveTagsRequest | ActionRemoveTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsErrorBody]:
        """Removes the specified tags from the specified Elastic Load Balancing resources. You can remove the tags for
        one or more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups,
        listeners, or rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRemoveTagsRequest | ActionRemoveTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_error_mapper,
            request_options=request_options,
        )


class AsyncTagApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags(
        self,
        body: ActionAddTagsRequest | ActionAddTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsErrorBody]:
        """Adds the specified tags to the specified Elastic Load Balancing resource. You can tag your Application Load
        Balancers, Network Load Balancers, Gateway Load Balancers, target groups, trust stores, listeners, and rules.
        Each tag consists of a key and an optional value. If a resource already has a tag with the same key, AddTags
        updates its value.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAddTagsRequest | ActionAddTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_error_mapper,
            request_options=request_options,
        )

    async def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTagsErrorBody]:
        """Describes the tags for the specified Elastic Load Balancing resources. You can describe the tags for one or
        more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups, listeners, or
        rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeTagsRequest | ActionDescribeTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_tags_error_mapper,
            request_options=request_options,
        )

    async def remove_tags(
        self,
        body: ActionRemoveTagsRequest | ActionRemoveTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsErrorBody]:
        """Removes the specified tags from the specified Elastic Load Balancing resources. You can remove the tags for
        one or more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups,
        listeners, or rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRemoveTagsRequest | ActionRemoveTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_error_mapper,
            request_options=request_options,
        )
