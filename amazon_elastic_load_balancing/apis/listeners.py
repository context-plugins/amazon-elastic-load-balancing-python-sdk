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
from ..errors.create_listener_error import CreateListenerErrorBody, create_listener_error_mapper
from ..errors.delete_listener_error import DeleteListenerErrorBody, delete_listener_error_mapper
from ..errors.describe_listeners_error import DescribeListenersErrorBody, describe_listeners_error_mapper
from ..errors.modify_listener_error import ModifyListenerErrorBody, modify_listener_error_mapper
from ..models.action_create_listener_request import ActionCreateListenerRequest, ActionCreateListenerRequestDict
from ..models.action_delete_listener_request import ActionDeleteListenerRequest, ActionDeleteListenerRequestDict
from ..models.action_describe_listeners_request import (
    ActionDescribeListenersRequest,
    ActionDescribeListenersRequestDict,
)
from ..models.action_modify_listener_request import ActionModifyListenerRequest, ActionModifyListenerRequestDict
from ..server.server import Server


class Listeners:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListenersWithRawResponse(client, server, auth)

    def create_listener(
        self,
        body: ActionCreateListenerRequest | ActionCreateListenerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a listener for the specified Application Load Balancer, Network Load Balancer, or Gateway Load
        Balancer. For more information, see the following: Listeners for your Application Load Balancers Listeners for
        your Network Load Balancers Listeners for your Gateway Load Balancers This operation is idempotent, which means
        that it completes at most one time. If you attempt to create multiple listeners with the same settings, each
        call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ALPNPolicyNotSupportedException; CertificateNotFoundException; DuplicateListenerException;
                IncompatibleProtocolsException; InvalidConfigurationRequestException;
                InvalidLoadBalancerActionException; LoadBalancerNotFoundException; SSLPolicyNotFoundException;
                TargetGroupAssociationLimitException; TargetGroupNotFoundException; TooManyActionsException;
                TooManyCertificatesException; TooManyListenersException; TooManyRegistrationsForTargetIdException;
                TooManyTagsException; TooManyTargetsException; TooManyUniqueTargetGroupsPerLoadBalancerException;
                TrustStoreNotFoundException; TrustStoreNotReadyException; UnsupportedProtocolException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_listener(body, request_options=request_options))

    def delete_listener(
        self,
        body: ActionDeleteListenerRequest | ActionDeleteListenerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified listener. Alternatively, your listener is deleted when you delete the load balancer to
        which it is attached.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_listener(body, request_options=request_options))

    def describe_listeners(
        self,
        body: ActionDescribeListenersRequest | ActionDescribeListenersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified listeners or the listeners for the specified Application Load Balancer, Network Load
        Balancer, or Gateway Load Balancer. You must specify either a load balancer or one or more listeners.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; LoadBalancerNotFoundException; UnsupportedProtocolException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.describe_listeners(body, request_options=request_options))

    def modify_listener(
        self,
        body: ActionModifyListenerRequest | ActionModifyListenerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the specified properties of the specified listener. Any properties that you do not specify remain
        unchanged. Changing the protocol from HTTPS to HTTP, or from TLS to TCP, removes the security policy and default
        certificate properties. If you change the protocol from HTTP to HTTPS, or from TCP to TLS, you must add the
        security policy and default certificate properties. To add an item to a list, remove an item from a list, or
        update an item in a list, you must provide the entire list. For example, to add an action, specify a list with
        the current actions plus the new action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ALPNPolicyNotSupportedException; CertificateNotFoundException; DuplicateListenerException;
                IncompatibleProtocolsException; InvalidConfigurationRequestException;
                InvalidLoadBalancerActionException; ListenerNotFoundException; SSLPolicyNotFoundException;
                TargetGroupAssociationLimitException; TargetGroupNotFoundException; TooManyActionsException;
                TooManyCertificatesException; TooManyListenersException; TooManyRegistrationsForTargetIdException;
                TooManyTargetsException; TooManyUniqueTargetGroupsPerLoadBalancerException; TrustStoreNotFoundException;
                TrustStoreNotReadyException; UnsupportedProtocolException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_listener(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListenersWithRawResponse:
        return self._with_raw_response


class AsyncListeners:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListenersWithRawResponse(client, server, auth)

    async def create_listener(
        self,
        body: ActionCreateListenerRequest | ActionCreateListenerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a listener for the specified Application Load Balancer, Network Load Balancer, or Gateway Load
        Balancer. For more information, see the following: Listeners for your Application Load Balancers Listeners for
        your Network Load Balancers Listeners for your Gateway Load Balancers This operation is idempotent, which means
        that it completes at most one time. If you attempt to create multiple listeners with the same settings, each
        call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ALPNPolicyNotSupportedException; CertificateNotFoundException; DuplicateListenerException;
                IncompatibleProtocolsException; InvalidConfigurationRequestException;
                InvalidLoadBalancerActionException; LoadBalancerNotFoundException; SSLPolicyNotFoundException;
                TargetGroupAssociationLimitException; TargetGroupNotFoundException; TooManyActionsException;
                TooManyCertificatesException; TooManyListenersException; TooManyRegistrationsForTargetIdException;
                TooManyTagsException; TooManyTargetsException; TooManyUniqueTargetGroupsPerLoadBalancerException;
                TrustStoreNotFoundException; TrustStoreNotReadyException; UnsupportedProtocolException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_listener(body, request_options=request_options))

    async def delete_listener(
        self,
        body: ActionDeleteListenerRequest | ActionDeleteListenerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified listener. Alternatively, your listener is deleted when you delete the load balancer to
        which it is attached.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_listener(body, request_options=request_options))

    async def describe_listeners(
        self,
        body: ActionDescribeListenersRequest | ActionDescribeListenersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified listeners or the listeners for the specified Application Load Balancer, Network Load
        Balancer, or Gateway Load Balancer. You must specify either a load balancer or one or more listeners.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; LoadBalancerNotFoundException; UnsupportedProtocolException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_listeners(body, request_options=request_options))

    async def modify_listener(
        self,
        body: ActionModifyListenerRequest | ActionModifyListenerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the specified properties of the specified listener. Any properties that you do not specify remain
        unchanged. Changing the protocol from HTTPS to HTTP, or from TLS to TCP, removes the security policy and default
        certificate properties. If you change the protocol from HTTP to HTTPS, or from TCP to TLS, you must add the
        security policy and default certificate properties. To add an item to a list, remove an item from a list, or
        update an item in a list, you must provide the entire list. For example, to add an action, specify a list with
        the current actions plus the new action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ALPNPolicyNotSupportedException; CertificateNotFoundException; DuplicateListenerException;
                IncompatibleProtocolsException; InvalidConfigurationRequestException;
                InvalidLoadBalancerActionException; ListenerNotFoundException; SSLPolicyNotFoundException;
                TargetGroupAssociationLimitException; TargetGroupNotFoundException; TooManyActionsException;
                TooManyCertificatesException; TooManyListenersException; TooManyRegistrationsForTargetIdException;
                TooManyTargetsException; TooManyUniqueTargetGroupsPerLoadBalancerException; TrustStoreNotFoundException;
                TrustStoreNotReadyException; UnsupportedProtocolException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_listener(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListenersWithRawResponse:
        return self._with_raw_response


class ListenersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_listener(
        self,
        body: ActionCreateListenerRequest | ActionCreateListenerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateListenerErrorBody]:
        """Creates a listener for the specified Application Load Balancer, Network Load Balancer, or Gateway Load
        Balancer. For more information, see the following: Listeners for your Application Load Balancers Listeners for
        your Network Load Balancers Listeners for your Gateway Load Balancers This operation is idempotent, which means
        that it completes at most one time. If you attempt to create multiple listeners with the same settings, each
        call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateListener"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateListenerRequest | ActionCreateListenerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_listener_error_mapper,
            request_options=request_options,
        )

    def delete_listener(
        self,
        body: ActionDeleteListenerRequest | ActionDeleteListenerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteListenerErrorBody]:
        """Deletes the specified listener. Alternatively, your listener is deleted when you delete the load balancer to
        which it is attached.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteListener"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteListenerRequest | ActionDeleteListenerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_listener_error_mapper,
            request_options=request_options,
        )

    def describe_listeners(
        self,
        body: ActionDescribeListenersRequest | ActionDescribeListenersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeListenersErrorBody]:
        """Describes the specified listeners or the listeners for the specified Application Load Balancer, Network Load
        Balancer, or Gateway Load Balancer. You must specify either a load balancer or one or more listeners.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeListeners"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeListenersRequest | ActionDescribeListenersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_listeners_error_mapper,
            request_options=request_options,
        )

    def modify_listener(
        self,
        body: ActionModifyListenerRequest | ActionModifyListenerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyListenerErrorBody]:
        """Replaces the specified properties of the specified listener. Any properties that you do not specify remain
        unchanged. Changing the protocol from HTTPS to HTTP, or from TLS to TCP, removes the security policy and default
        certificate properties. If you change the protocol from HTTP to HTTPS, or from TCP to TLS, you must add the
        security policy and default certificate properties. To add an item to a list, remove an item from a list, or
        update an item in a list, you must provide the entire list. For example, to add an action, specify a list with
        the current actions plus the new action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyListener"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyListenerRequest | ActionModifyListenerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_listener_error_mapper,
            request_options=request_options,
        )


class AsyncListenersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_listener(
        self,
        body: ActionCreateListenerRequest | ActionCreateListenerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateListenerErrorBody]:
        """Creates a listener for the specified Application Load Balancer, Network Load Balancer, or Gateway Load
        Balancer. For more information, see the following: Listeners for your Application Load Balancers Listeners for
        your Network Load Balancers Listeners for your Gateway Load Balancers This operation is idempotent, which means
        that it completes at most one time. If you attempt to create multiple listeners with the same settings, each
        call succeeds.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateListener"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateListenerRequest | ActionCreateListenerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_listener_error_mapper,
            request_options=request_options,
        )

    async def delete_listener(
        self,
        body: ActionDeleteListenerRequest | ActionDeleteListenerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteListenerErrorBody]:
        """Deletes the specified listener. Alternatively, your listener is deleted when you delete the load balancer to
        which it is attached.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteListener"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteListenerRequest | ActionDeleteListenerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_listener_error_mapper,
            request_options=request_options,
        )

    async def describe_listeners(
        self,
        body: ActionDescribeListenersRequest | ActionDescribeListenersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeListenersErrorBody]:
        """Describes the specified listeners or the listeners for the specified Application Load Balancer, Network Load
        Balancer, or Gateway Load Balancer. You must specify either a load balancer or one or more listeners.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeListeners"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeListenersRequest | ActionDescribeListenersRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_listeners_error_mapper,
            request_options=request_options,
        )

    async def modify_listener(
        self,
        body: ActionModifyListenerRequest | ActionModifyListenerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyListenerErrorBody]:
        """Replaces the specified properties of the specified listener. Any properties that you do not specify remain
        unchanged. Changing the protocol from HTTPS to HTTP, or from TLS to TCP, removes the security policy and default
        certificate properties. If you change the protocol from HTTP to HTTPS, or from TCP to TLS, you must add the
        security policy and default certificate properties. To add an item to a list, remove an item from a list, or
        update an item in a list, you must provide the entire list. For example, to add an action, specify a list with
        the current actions plus the new action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyListener"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyListenerRequest | ActionModifyListenerRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_listener_error_mapper,
            request_options=request_options,
        )
