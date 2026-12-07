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
from ..errors.create_rule_error import CreateRuleErrorBody, create_rule_error_mapper
from ..errors.delete_rule_error import DeleteRuleErrorBody, delete_rule_error_mapper
from ..errors.describe_rules_error import DescribeRulesErrorBody, describe_rules_error_mapper
from ..errors.modify_rule_error import ModifyRuleErrorBody, modify_rule_error_mapper
from ..models.action_create_rule_request import ActionCreateRuleRequest, ActionCreateRuleRequestDict
from ..models.action_delete_rule_request import ActionDeleteRuleRequest, ActionDeleteRuleRequestDict
from ..models.action_describe_rules_request import ActionDescribeRulesRequest, ActionDescribeRulesRequestDict
from ..models.action_modify_rule_request import ActionModifyRuleRequest, ActionModifyRuleRequestDict
from ..server.server import Server


class Rules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RulesWithRawResponse(client, server, auth)

    def create_rule(
        self,
        body: ActionCreateRuleRequest | ActionCreateRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a rule for the specified listener. The listener must be associated with an Application Load Balancer
        or a dual-stack Network Load Balancer. Each rule consists of a priority, one or more actions, and one or more
        conditions. Rules are evaluated in priority order, from the lowest value to the highest value. When the
        conditions for a rule are met, its actions are performed. If the conditions for no rules are met, the actions
        for the default rule are performed. For more information, see Listener rules in the Application Load Balancers
        Guide or Listener rules in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IncompatibleProtocolsException; InvalidConfigurationRequestException;
                InvalidLoadBalancerActionException; ListenerNotFoundException; PriorityInUseException;
                TargetGroupAssociationLimitException; TargetGroupNotFoundException; TooManyActionsException;
                TooManyRegistrationsForTargetIdException; TooManyRulesException; TooManyTagsException;
                TooManyTargetGroupsException; TooManyTargetsException;
                TooManyUniqueTargetGroupsPerLoadBalancerException; UnsupportedProtocolException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_rule(body, request_options=request_options))

    def delete_rule(
        self,
        body: ActionDeleteRuleRequest | ActionDeleteRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified rule. You can't delete the default rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotPermittedException; RuleNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_rule(body, request_options=request_options))

    def describe_rules(
        self,
        body: ActionDescribeRulesRequest | ActionDescribeRulesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified rules or the rules for the specified listener. You must specify either a listener or
        rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; RuleNotFoundException; UnsupportedProtocolException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_rules(body, request_options=request_options))

    def modify_rule(
        self,
        body: ActionModifyRuleRequest | ActionModifyRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the specified properties of the specified rule. Any properties that you do not specify are
        unchanged. To add an item to a list, remove an item from a list, or update an item in a list, you must provide
        the entire list. For example, to add an action, specify a list with the current actions plus the new action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IncompatibleProtocolsException; InvalidLoadBalancerActionException;
                OperationNotPermittedException; RuleNotFoundException; TargetGroupAssociationLimitException;
                TargetGroupNotFoundException; TooManyActionsException; TooManyRegistrationsForTargetIdException;
                TooManyTargetsException; TooManyUniqueTargetGroupsPerLoadBalancerException; UnsupportedProtocolException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_rule(body, request_options=request_options))

    @property
    def with_raw_response(self) -> RulesWithRawResponse:
        return self._with_raw_response


class AsyncRules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRulesWithRawResponse(client, server, auth)

    async def create_rule(
        self,
        body: ActionCreateRuleRequest | ActionCreateRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a rule for the specified listener. The listener must be associated with an Application Load Balancer
        or a dual-stack Network Load Balancer. Each rule consists of a priority, one or more actions, and one or more
        conditions. Rules are evaluated in priority order, from the lowest value to the highest value. When the
        conditions for a rule are met, its actions are performed. If the conditions for no rules are met, the actions
        for the default rule are performed. For more information, see Listener rules in the Application Load Balancers
        Guide or Listener rules in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IncompatibleProtocolsException; InvalidConfigurationRequestException;
                InvalidLoadBalancerActionException; ListenerNotFoundException; PriorityInUseException;
                TargetGroupAssociationLimitException; TargetGroupNotFoundException; TooManyActionsException;
                TooManyRegistrationsForTargetIdException; TooManyRulesException; TooManyTagsException;
                TooManyTargetGroupsException; TooManyTargetsException;
                TooManyUniqueTargetGroupsPerLoadBalancerException; UnsupportedProtocolException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_rule(body, request_options=request_options))

    async def delete_rule(
        self,
        body: ActionDeleteRuleRequest | ActionDeleteRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified rule. You can't delete the default rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotPermittedException; RuleNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_rule(body, request_options=request_options))

    async def describe_rules(
        self,
        body: ActionDescribeRulesRequest | ActionDescribeRulesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified rules or the rules for the specified listener. You must specify either a listener or
        rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException; RuleNotFoundException; UnsupportedProtocolException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_rules(body, request_options=request_options))

    async def modify_rule(
        self,
        body: ActionModifyRuleRequest | ActionModifyRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the specified properties of the specified rule. Any properties that you do not specify are
        unchanged. To add an item to a list, remove an item from a list, or update an item in a list, you must provide
        the entire list. For example, to add an action, specify a list with the current actions plus the new action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IncompatibleProtocolsException; InvalidLoadBalancerActionException;
                OperationNotPermittedException; RuleNotFoundException; TargetGroupAssociationLimitException;
                TargetGroupNotFoundException; TooManyActionsException; TooManyRegistrationsForTargetIdException;
                TooManyTargetsException; TooManyUniqueTargetGroupsPerLoadBalancerException; UnsupportedProtocolException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_rule(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRulesWithRawResponse:
        return self._with_raw_response


class RulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_rule(
        self,
        body: ActionCreateRuleRequest | ActionCreateRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRuleErrorBody]:
        """Creates a rule for the specified listener. The listener must be associated with an Application Load Balancer
        or a dual-stack Network Load Balancer. Each rule consists of a priority, one or more actions, and one or more
        conditions. Rules are evaluated in priority order, from the lowest value to the highest value. When the
        conditions for a rule are met, its actions are performed. If the conditions for no rules are met, the actions
        for the default rule are performed. For more information, see Listener rules in the Application Load Balancers
        Guide or Listener rules in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateRuleRequest | ActionCreateRuleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_rule_error_mapper,
            request_options=request_options,
        )

    def delete_rule(
        self,
        body: ActionDeleteRuleRequest | ActionDeleteRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRuleErrorBody]:
        """Deletes the specified rule. You can't delete the default rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteRuleRequest | ActionDeleteRuleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_rule_error_mapper,
            request_options=request_options,
        )

    def describe_rules(
        self,
        body: ActionDescribeRulesRequest | ActionDescribeRulesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRulesErrorBody]:
        """Describes the specified rules or the rules for the specified listener. You must specify either a listener or
        rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeRulesRequest | ActionDescribeRulesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_rules_error_mapper,
            request_options=request_options,
        )

    def modify_rule(
        self,
        body: ActionModifyRuleRequest | ActionModifyRuleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyRuleErrorBody]:
        """Replaces the specified properties of the specified rule. Any properties that you do not specify are
        unchanged. To add an item to a list, remove an item from a list, or update an item in a list, you must provide
        the entire list. For example, to add an action, specify a list with the current actions plus the new action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyRuleRequest | ActionModifyRuleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_rule_error_mapper,
            request_options=request_options,
        )


class AsyncRulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_rule(
        self,
        body: ActionCreateRuleRequest | ActionCreateRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRuleErrorBody]:
        """Creates a rule for the specified listener. The listener must be associated with an Application Load Balancer
        or a dual-stack Network Load Balancer. Each rule consists of a priority, one or more actions, and one or more
        conditions. Rules are evaluated in priority order, from the lowest value to the highest value. When the
        conditions for a rule are met, its actions are performed. If the conditions for no rules are met, the actions
        for the default rule are performed. For more information, see Listener rules in the Application Load Balancers
        Guide or Listener rules in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateRuleRequest | ActionCreateRuleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_rule(
        self,
        body: ActionDeleteRuleRequest | ActionDeleteRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRuleErrorBody]:
        """Deletes the specified rule. You can't delete the default rule.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteRuleRequest | ActionDeleteRuleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_rule_error_mapper,
            request_options=request_options,
        )

    async def describe_rules(
        self,
        body: ActionDescribeRulesRequest | ActionDescribeRulesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRulesErrorBody]:
        """Describes the specified rules or the rules for the specified listener. You must specify either a listener or
        rules.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeRulesRequest | ActionDescribeRulesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_rules_error_mapper,
            request_options=request_options,
        )

    async def modify_rule(
        self,
        body: ActionModifyRuleRequest | ActionModifyRuleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyRuleErrorBody]:
        """Replaces the specified properties of the specified rule. Any properties that you do not specify are
        unchanged. To add an item to a list, remove an item from a list, or update an item in a list, you must provide
        the entire list. For example, to add an action, specify a list with the current actions plus the new action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyRule"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyRuleRequest | ActionModifyRuleRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_rule_error_mapper,
            request_options=request_options,
        )
