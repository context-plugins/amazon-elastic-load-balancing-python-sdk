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
from ..errors.create_load_balancer_policy_error import (
    CreateLoadBalancerPolicyErrorBody,
    create_load_balancer_policy_error_mapper,
)
from ..errors.delete_load_balancer_policy_error import (
    DeleteLoadBalancerPolicyErrorBody,
    delete_load_balancer_policy_error_mapper,
)
from ..errors.describe_load_balancer_policies_error import (
    DescribeLoadBalancerPoliciesErrorBody,
    describe_load_balancer_policies_error_mapper,
)
from ..errors.set_load_balancer_policies_for_backend_server_error import (
    SetLoadBalancerPoliciesForBackendServerErrorBody,
    set_load_balancer_policies_for_backend_server_error_mapper,
)
from ..models.action_create_load_balancer_policy_request import (
    ActionCreateLoadBalancerPolicyRequest,
    ActionCreateLoadBalancerPolicyRequestDict,
)
from ..models.action_delete_load_balancer_policy_request import (
    ActionDeleteLoadBalancerPolicyRequest,
    ActionDeleteLoadBalancerPolicyRequestDict,
)
from ..models.action_describe_load_balancer_policies_request import (
    ActionDescribeLoadBalancerPoliciesRequest,
    ActionDescribeLoadBalancerPoliciesRequestDict,
)
from ..models.action_set_load_balancer_policies_for_backend_server_request import (
    ActionSetLoadBalancerPoliciesForBackendServerRequest,
    ActionSetLoadBalancerPoliciesForBackendServerRequestDict,
)
from ..server.server import Server


class LoadBalancerPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LoadBalancerPolicyWithRawResponse(client, server, auth)

    def create_load_balancer_policy(
        self,
        body: ActionCreateLoadBalancerPolicyRequest | ActionCreateLoadBalancerPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a policy with the specified attributes for the specified load balancer. Policies are settings that
        are saved for your load balancer and that can be applied to the listener or the application server, depending on
        the policy type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; DuplicatePolicyNameException; PolicyTypeNotFoundException;
                TooManyPoliciesException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_load_balancer_policy(body, request_options=request_options))

    def delete_load_balancer_policy(
        self,
        body: ActionDeleteLoadBalancerPolicyRequest | ActionDeleteLoadBalancerPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified policy from the specified load balancer. This policy must not be enabled for any
        listeners.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_load_balancer_policy(body, request_options=request_options))

    def describe_load_balancer_policies(
        self,
        body: ActionDescribeLoadBalancerPoliciesRequest | ActionDescribeLoadBalancerPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified policies. If you specify a load balancer name, the action returns the descriptions of
        all policies created for the load balancer. If you specify a policy name associated with your load balancer, the
        action returns the description of that policy. If you don't specify a load balancer name, the action returns
        descriptions of the specified sample policies, or descriptions of all sample policies. The names of the sample
        policies have the ELBSample- prefix.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; PolicyNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_load_balancer_policies(body, request_options=request_options))

    def set_load_balancer_policies_for_backend_server(
        self,
        body: (
            ActionSetLoadBalancerPoliciesForBackendServerRequest
            | ActionSetLoadBalancerPoliciesForBackendServerRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the set of policies associated with the specified port on which the EC2 instance is listening with a
        new set of policies. At this time, only the back-end server authentication policy type can be applied to the
        instance ports; this policy type is composed of multiple public key policies. Each time you use
        SetLoadBalancerPoliciesForBackendServer to enable the policies, use the PolicyNames parameter to list the
        policies that you want to enable. You can use DescribeLoadBalancers or DescribeLoadBalancerPolicies to verify
        that the policy is associated with the EC2 instance. For more information about enabling back-end instance
        authentication, see Configure Back-end Instance Authentication in the Classic Load Balancers Guide. For more
        information about Proxy Protocol, see Configure Proxy Protocol Support in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; PolicyNotFoundException InvalidConfigurationRequestException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.set_load_balancer_policies_for_backend_server(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LoadBalancerPolicyWithRawResponse:
        return self._with_raw_response


class AsyncLoadBalancerPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLoadBalancerPolicyWithRawResponse(client, server, auth)

    async def create_load_balancer_policy(
        self,
        body: ActionCreateLoadBalancerPolicyRequest | ActionCreateLoadBalancerPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a policy with the specified attributes for the specified load balancer. Policies are settings that
        are saved for your load balancer and that can be applied to the listener or the application server, depending on
        the policy type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; DuplicatePolicyNameException; PolicyTypeNotFoundException;
                TooManyPoliciesException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_load_balancer_policy(body, request_options=request_options))

    async def delete_load_balancer_policy(
        self,
        body: ActionDeleteLoadBalancerPolicyRequest | ActionDeleteLoadBalancerPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified policy from the specified load balancer. This policy must not be enabled for any
        listeners.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_load_balancer_policy(body, request_options=request_options))

    async def describe_load_balancer_policies(
        self,
        body: ActionDescribeLoadBalancerPoliciesRequest | ActionDescribeLoadBalancerPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified policies. If you specify a load balancer name, the action returns the descriptions of
        all policies created for the load balancer. If you specify a policy name associated with your load balancer, the
        action returns the description of that policy. If you don't specify a load balancer name, the action returns
        descriptions of the specified sample policies, or descriptions of all sample policies. The names of the sample
        policies have the ELBSample- prefix.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; PolicyNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_load_balancer_policies(body, request_options=request_options)
        )

    async def set_load_balancer_policies_for_backend_server(
        self,
        body: (
            ActionSetLoadBalancerPoliciesForBackendServerRequest
            | ActionSetLoadBalancerPoliciesForBackendServerRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the set of policies associated with the specified port on which the EC2 instance is listening with a
        new set of policies. At this time, only the back-end server authentication policy type can be applied to the
        instance ports; this policy type is composed of multiple public key policies. Each time you use
        SetLoadBalancerPoliciesForBackendServer to enable the policies, use the PolicyNames parameter to list the
        policies that you want to enable. You can use DescribeLoadBalancers or DescribeLoadBalancerPolicies to verify
        that the policy is associated with the EC2 instance. For more information about enabling back-end instance
        authentication, see Configure Back-end Instance Authentication in the Classic Load Balancers Guide. For more
        information about Proxy Protocol, see Configure Proxy Protocol Support in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; PolicyNotFoundException InvalidConfigurationRequestException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_load_balancer_policies_for_backend_server(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLoadBalancerPolicyWithRawResponse:
        return self._with_raw_response


class LoadBalancerPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_load_balancer_policy(
        self,
        body: ActionCreateLoadBalancerPolicyRequest | ActionCreateLoadBalancerPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoadBalancerPolicyErrorBody]:
        """Creates a policy with the specified attributes for the specified load balancer. Policies are settings that
        are saved for your load balancer and that can be applied to the listener or the application server, depending on
        the policy type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLoadBalancerPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLoadBalancerPolicyRequest | ActionCreateLoadBalancerPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_load_balancer_policy_error_mapper,
            request_options=request_options,
        )

    def delete_load_balancer_policy(
        self,
        body: ActionDeleteLoadBalancerPolicyRequest | ActionDeleteLoadBalancerPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoadBalancerPolicyErrorBody]:
        """Deletes the specified policy from the specified load balancer. This policy must not be enabled for any
        listeners.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLoadBalancerPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLoadBalancerPolicyRequest | ActionDeleteLoadBalancerPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_load_balancer_policy_error_mapper,
            request_options=request_options,
        )

    def describe_load_balancer_policies(
        self,
        body: ActionDescribeLoadBalancerPoliciesRequest | ActionDescribeLoadBalancerPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancerPoliciesErrorBody]:
        """Describes the specified policies. If you specify a load balancer name, the action returns the descriptions of
        all policies created for the load balancer. If you specify a policy name associated with your load balancer, the
        action returns the description of that policy. If you don't specify a load balancer name, the action returns
        descriptions of the specified sample policies, or descriptions of all sample policies. The names of the sample
        policies have the ELBSample- prefix.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancerPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLoadBalancerPoliciesRequest | ActionDescribeLoadBalancerPoliciesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_load_balancer_policies_error_mapper,
            request_options=request_options,
        )

    def set_load_balancer_policies_for_backend_server(
        self,
        body: (
            ActionSetLoadBalancerPoliciesForBackendServerRequest
            | ActionSetLoadBalancerPoliciesForBackendServerRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetLoadBalancerPoliciesForBackendServerErrorBody]:
        """Replaces the set of policies associated with the specified port on which the EC2 instance is listening with a
        new set of policies. At this time, only the back-end server authentication policy type can be applied to the
        instance ports; this policy type is composed of multiple public key policies. Each time you use
        SetLoadBalancerPoliciesForBackendServer to enable the policies, use the PolicyNames parameter to list the
        policies that you want to enable. You can use DescribeLoadBalancers or DescribeLoadBalancerPolicies to verify
        that the policy is associated with the EC2 instance. For more information about enabling back-end instance
        authentication, see Configure Back-end Instance Authentication in the Classic Load Balancers Guide. For more
        information about Proxy Protocol, see Configure Proxy Protocol Support in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetLoadBalancerPoliciesForBackendServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionSetLoadBalancerPoliciesForBackendServerRequest
                        | ActionSetLoadBalancerPoliciesForBackendServerRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_load_balancer_policies_for_backend_server_error_mapper,
            request_options=request_options,
        )


class AsyncLoadBalancerPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_load_balancer_policy(
        self,
        body: ActionCreateLoadBalancerPolicyRequest | ActionCreateLoadBalancerPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoadBalancerPolicyErrorBody]:
        """Creates a policy with the specified attributes for the specified load balancer. Policies are settings that
        are saved for your load balancer and that can be applied to the listener or the application server, depending on
        the policy type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLoadBalancerPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLoadBalancerPolicyRequest | ActionCreateLoadBalancerPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_load_balancer_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_load_balancer_policy(
        self,
        body: ActionDeleteLoadBalancerPolicyRequest | ActionDeleteLoadBalancerPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoadBalancerPolicyErrorBody]:
        """Deletes the specified policy from the specified load balancer. This policy must not be enabled for any
        listeners.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLoadBalancerPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLoadBalancerPolicyRequest | ActionDeleteLoadBalancerPolicyRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_load_balancer_policy_error_mapper,
            request_options=request_options,
        )

    async def describe_load_balancer_policies(
        self,
        body: ActionDescribeLoadBalancerPoliciesRequest | ActionDescribeLoadBalancerPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancerPoliciesErrorBody]:
        """Describes the specified policies. If you specify a load balancer name, the action returns the descriptions of
        all policies created for the load balancer. If you specify a policy name associated with your load balancer, the
        action returns the description of that policy. If you don't specify a load balancer name, the action returns
        descriptions of the specified sample policies, or descriptions of all sample policies. The names of the sample
        policies have the ELBSample- prefix.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancerPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLoadBalancerPoliciesRequest | ActionDescribeLoadBalancerPoliciesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_load_balancer_policies_error_mapper,
            request_options=request_options,
        )

    async def set_load_balancer_policies_for_backend_server(
        self,
        body: (
            ActionSetLoadBalancerPoliciesForBackendServerRequest
            | ActionSetLoadBalancerPoliciesForBackendServerRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetLoadBalancerPoliciesForBackendServerErrorBody]:
        """Replaces the set of policies associated with the specified port on which the EC2 instance is listening with a
        new set of policies. At this time, only the back-end server authentication policy type can be applied to the
        instance ports; this policy type is composed of multiple public key policies. Each time you use
        SetLoadBalancerPoliciesForBackendServer to enable the policies, use the PolicyNames parameter to list the
        policies that you want to enable. You can use DescribeLoadBalancers or DescribeLoadBalancerPolicies to verify
        that the policy is associated with the EC2 instance. For more information about enabling back-end instance
        authentication, see Configure Back-end Instance Authentication in the Classic Load Balancers Guide. For more
        information about Proxy Protocol, see Configure Proxy Protocol Support in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetLoadBalancerPoliciesForBackendServer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionSetLoadBalancerPoliciesForBackendServerRequest
                        | ActionSetLoadBalancerPoliciesForBackendServerRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_load_balancer_policies_for_backend_server_error_mapper,
            request_options=request_options,
        )
