from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.apply_security_groups_to_load_balancer_error import (
    ApplySecurityGroupsToLoadBalancerErrorBody,
    apply_security_groups_to_load_balancer_error_mapper,
)
from ..errors.configure_health_check_error import ConfigureHealthCheckErrorBody, configure_health_check_error_mapper
from ..errors.create_app_cookie_stickiness_policy_error import (
    CreateAppCookieStickinessPolicyErrorBody,
    create_app_cookie_stickiness_policy_error_mapper,
)
from ..errors.create_lb_cookie_stickiness_policy_error import (
    CreateLbCookieStickinessPolicyErrorBody,
    create_lb_cookie_stickiness_policy_error_mapper,
)
from ..errors.create_load_balancer_listeners_error import (
    CreateLoadBalancerListenersErrorBody,
    create_load_balancer_listeners_error_mapper,
)
from ..errors.delete_load_balancer_listeners_error import (
    DeleteLoadBalancerListenersErrorBody,
    delete_load_balancer_listeners_error_mapper,
)
from ..errors.delete_shared_trust_store_association_error import (
    DeleteSharedTrustStoreAssociationErrorBody,
    delete_shared_trust_store_association_error_mapper,
)
from ..errors.deregister_instances_from_load_balancer_error import (
    DeregisterInstancesFromLoadBalancerErrorBody,
    deregister_instances_from_load_balancer_error_mapper,
)
from ..errors.describe_capacity_reservation_error import (
    DescribeCapacityReservationErrorBody,
    describe_capacity_reservation_error_mapper,
)
from ..errors.describe_instance_health_error import (
    DescribeInstanceHealthErrorBody,
    describe_instance_health_error_mapper,
)
from ..errors.describe_listener_attributes_error import (
    DescribeListenerAttributesErrorBody,
    describe_listener_attributes_error_mapper,
)
from ..errors.describe_load_balancer_attributes_error import (
    DescribeLoadBalancerAttributesErrorBody,
    describe_load_balancer_attributes_error_mapper,
)
from ..errors.describe_load_balancer_policy_types_error import (
    DescribeLoadBalancerPolicyTypesErrorBody,
    describe_load_balancer_policy_types_error_mapper,
)
from ..errors.describe_ssl_policies_error import DescribeSslPoliciesErrorBody, describe_ssl_policies_error_mapper
from ..errors.describe_target_group_attributes_error import (
    DescribeTargetGroupAttributesErrorBody,
    describe_target_group_attributes_error_mapper,
)
from ..errors.describe_target_health_error import DescribeTargetHealthErrorBody, describe_target_health_error_mapper
from ..errors.describe_trust_store_associations_error import (
    DescribeTrustStoreAssociationsErrorBody,
    describe_trust_store_associations_error_mapper,
)
from ..errors.disable_availability_zones_for_load_balancer_error import (
    DisableAvailabilityZonesForLoadBalancerErrorBody,
    disable_availability_zones_for_load_balancer_error_mapper,
)
from ..errors.enable_availability_zones_for_load_balancer_error import (
    EnableAvailabilityZonesForLoadBalancerErrorBody,
    enable_availability_zones_for_load_balancer_error_mapper,
)
from ..errors.get_resource_policy_error import GetResourcePolicyErrorBody, get_resource_policy_error_mapper
from ..errors.get_trust_store_ca_certificates_bundle_error import (
    GetTrustStoreCaCertificatesBundleErrorBody,
    get_trust_store_ca_certificates_bundle_error_mapper,
)
from ..errors.get_trust_store_revocation_content_error import (
    GetTrustStoreRevocationContentErrorBody,
    get_trust_store_revocation_content_error_mapper,
)
from ..errors.modify_capacity_reservation_error import (
    ModifyCapacityReservationErrorBody,
    modify_capacity_reservation_error_mapper,
)
from ..errors.modify_ip_pools_error import ModifyIpPoolsErrorBody, modify_ip_pools_error_mapper
from ..errors.modify_listener_attributes_error import (
    ModifyListenerAttributesErrorBody,
    modify_listener_attributes_error_mapper,
)
from ..errors.modify_load_balancer_attributes2_error import (
    ModifyLoadBalancerAttributes2ErrorBody,
    modify_load_balancer_attributes2_error_mapper,
)
from ..errors.modify_target_group_attributes_error import (
    ModifyTargetGroupAttributesErrorBody,
    modify_target_group_attributes_error_mapper,
)
from ..errors.register_instances_with_load_balancer_error import (
    RegisterInstancesWithLoadBalancerErrorBody,
    register_instances_with_load_balancer_error_mapper,
)
from ..errors.set_ip_address_type_error import SetIpAddressTypeErrorBody, set_ip_address_type_error_mapper
from ..errors.set_load_balancer_listener_ssl_certificate_error import (
    SetLoadBalancerListenerSslCertificateErrorBody,
    set_load_balancer_listener_ssl_certificate_error_mapper,
)
from ..errors.set_load_balancer_policies_of_listener_error import (
    SetLoadBalancerPoliciesOfListenerErrorBody,
    set_load_balancer_policies_of_listener_error_mapper,
)
from ..errors.set_rule_priorities_error import SetRulePrioritiesErrorBody, set_rule_priorities_error_mapper
from ..errors.set_security_groups_error import SetSecurityGroupsErrorBody, set_security_groups_error_mapper
from ..errors.set_subnets_error import SetSubnetsErrorBody, set_subnets_error_mapper
from ..models.action_apply_security_groups_to_load_balancer_request import (
    ActionApplySecurityGroupsToLoadBalancerRequest,
    ActionApplySecurityGroupsToLoadBalancerRequestDict,
)
from ..models.action_configure_health_check_request import (
    ActionConfigureHealthCheckRequest,
    ActionConfigureHealthCheckRequestDict,
)
from ..models.action_create_app_cookie_stickiness_policy_request import (
    ActionCreateAppCookieStickinessPolicyRequest,
    ActionCreateAppCookieStickinessPolicyRequestDict,
)
from ..models.action_create_lb_cookie_stickiness_policy_request import (
    ActionCreateLbCookieStickinessPolicyRequest,
    ActionCreateLbCookieStickinessPolicyRequestDict,
)
from ..models.action_create_load_balancer_listeners_request import (
    ActionCreateLoadBalancerListenersRequest,
    ActionCreateLoadBalancerListenersRequestDict,
)
from ..models.action_delete_load_balancer_listeners_request import (
    ActionDeleteLoadBalancerListenersRequest,
    ActionDeleteLoadBalancerListenersRequestDict,
)
from ..models.action_delete_shared_trust_store_association_request import (
    ActionDeleteSharedTrustStoreAssociationRequest,
    ActionDeleteSharedTrustStoreAssociationRequestDict,
)
from ..models.action_deregister_instances_from_load_balancer_request import (
    ActionDeregisterInstancesFromLoadBalancerRequest,
    ActionDeregisterInstancesFromLoadBalancerRequestDict,
)
from ..models.action_describe_account_limits_request import (
    ActionDescribeAccountLimitsRequest,
    ActionDescribeAccountLimitsRequestDict,
)
from ..models.action_describe_capacity_reservation_request import (
    ActionDescribeCapacityReservationRequest,
    ActionDescribeCapacityReservationRequestDict,
)
from ..models.action_describe_instance_health_request import (
    ActionDescribeInstanceHealthRequest,
    ActionDescribeInstanceHealthRequestDict,
)
from ..models.action_describe_listener_attributes_request import (
    ActionDescribeListenerAttributesRequest,
    ActionDescribeListenerAttributesRequestDict,
)
from ..models.action_describe_load_balancer_attributes_request import (
    ActionDescribeLoadBalancerAttributesRequest,
    ActionDescribeLoadBalancerAttributesRequestDict,
)
from ..models.action_describe_load_balancer_policy_types_request import (
    ActionDescribeLoadBalancerPolicyTypesRequest,
    ActionDescribeLoadBalancerPolicyTypesRequestDict,
)
from ..models.action_describe_ssl_policies_request import (
    ActionDescribeSslPoliciesRequest,
    ActionDescribeSslPoliciesRequestDict,
)
from ..models.action_describe_target_group_attributes_request import (
    ActionDescribeTargetGroupAttributesRequest,
    ActionDescribeTargetGroupAttributesRequestDict,
)
from ..models.action_describe_target_health_request import (
    ActionDescribeTargetHealthRequest,
    ActionDescribeTargetHealthRequestDict,
)
from ..models.action_describe_trust_store_associations_request import (
    ActionDescribeTrustStoreAssociationsRequest,
    ActionDescribeTrustStoreAssociationsRequestDict,
)
from ..models.action_disable_availability_zones_for_load_balancer_request import (
    ActionDisableAvailabilityZonesForLoadBalancerRequest,
    ActionDisableAvailabilityZonesForLoadBalancerRequestDict,
)
from ..models.action_enable_availability_zones_for_load_balancer_request import (
    ActionEnableAvailabilityZonesForLoadBalancerRequest,
    ActionEnableAvailabilityZonesForLoadBalancerRequestDict,
)
from ..models.action_get_resource_policy_request import (
    ActionGetResourcePolicyRequest,
    ActionGetResourcePolicyRequestDict,
)
from ..models.action_get_trust_store_ca_certificates_bundle_request import (
    ActionGetTrustStoreCaCertificatesBundleRequest,
    ActionGetTrustStoreCaCertificatesBundleRequestDict,
)
from ..models.action_get_trust_store_revocation_content_request import (
    ActionGetTrustStoreRevocationContentRequest,
    ActionGetTrustStoreRevocationContentRequestDict,
)
from ..models.action_modify_capacity_reservation_request import (
    ActionModifyCapacityReservationRequest,
    ActionModifyCapacityReservationRequestDict,
)
from ..models.action_modify_ip_pools_request import ActionModifyIpPoolsRequest, ActionModifyIpPoolsRequestDict
from ..models.action_modify_listener_attributes_request import (
    ActionModifyListenerAttributesRequest,
    ActionModifyListenerAttributesRequestDict,
)
from ..models.action_modify_load_balancer_attributes_request import (
    ActionModifyLoadBalancerAttributesRequest,
    ActionModifyLoadBalancerAttributesRequestDict,
)
from ..models.action_modify_target_group_attributes_request import (
    ActionModifyTargetGroupAttributesRequest,
    ActionModifyTargetGroupAttributesRequestDict,
)
from ..models.action_register_instances_with_load_balancer_request import (
    ActionRegisterInstancesWithLoadBalancerRequest,
    ActionRegisterInstancesWithLoadBalancerRequestDict,
)
from ..models.action_set_ip_address_type_request import ActionSetIpAddressTypeRequest, ActionSetIpAddressTypeRequestDict
from ..models.action_set_load_balancer_listener_ssl_certificate_request import (
    ActionSetLoadBalancerListenerSslCertificateRequest,
    ActionSetLoadBalancerListenerSslCertificateRequestDict,
)
from ..models.action_set_load_balancer_policies_of_listener_request import (
    ActionSetLoadBalancerPoliciesOfListenerRequest,
    ActionSetLoadBalancerPoliciesOfListenerRequestDict,
)
from ..models.action_set_rule_priorities_request import (
    ActionSetRulePrioritiesRequest,
    ActionSetRulePrioritiesRequestDict,
)
from ..models.action_set_security_groups_request import (
    ActionSetSecurityGroupsRequest,
    ActionSetSecurityGroupsRequestDict,
)
from ..models.action_set_subnets_request import ActionSetSubnetsRequest, ActionSetSubnetsRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def apply_security_groups_to_load_balancer(
        self,
        body: ActionApplySecurityGroupsToLoadBalancerRequest | ActionApplySecurityGroupsToLoadBalancerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates one or more security groups with your load balancer in a virtual private cloud (VPC). The
        specified security groups override the previously associated security groups. For more information, see Security
        Groups for Load Balancers in a VPC in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; InvalidSecurityGroupException InvalidConfigurationRequestException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.apply_security_groups_to_load_balancer(body, request_options=request_options)
        )

    def configure_health_check(
        self,
        body: ActionConfigureHealthCheckRequest | ActionConfigureHealthCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Specifies the health check settings to use when evaluating the health state of your EC2 instances. For more
        information, see Configure Health Checks for Your Load Balancer in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.configure_health_check(body, request_options=request_options))

    def create_app_cookie_stickiness_policy(
        self,
        body: ActionCreateAppCookieStickinessPolicyRequest | ActionCreateAppCookieStickinessPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a stickiness policy with sticky session lifetimes that follow that of an application-generated
        cookie. This policy can be associated only with HTTP/HTTPS listeners. This policy is similar to the policy
        created by CreateLBCookieStickinessPolicy, except that the lifetime of the special Elastic Load Balancing
        cookie, AWSELB, follows the lifetime of the application-generated cookie specified in the policy configuration.
        The load balancer only inserts a new stickiness cookie when the application response includes a new application
        cookie. If the application cookie is explicitly removed or expires, the session stops being sticky until a new
        application cookie is issued. For more information, see Application-Controlled Session Stickiness in the Classic
        Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; DuplicatePolicyNameException; TooManyPoliciesException
                InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_app_cookie_stickiness_policy(body, request_options=request_options)
        )

    def create_lb_cookie_stickiness_policy(
        self,
        body: ActionCreateLbCookieStickinessPolicyRequest | ActionCreateLbCookieStickinessPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a stickiness policy with sticky session lifetimes controlled by the lifetime of the browser
        (user-agent) or a specified expiration period. This policy can be associated only with HTTP/HTTPS listeners.
        When a load balancer implements this policy, the load balancer uses a special cookie to track the instance for
        each request. When the load balancer receives a request, it first checks to see if this cookie is present in the
        request. If so, the load balancer sends the request to the application server specified in the cookie. If not,
        the load balancer sends the request to a server that is chosen based on the existing load-balancing algorithm. A
        cookie is inserted into the response for binding subsequent requests from the same user to that server. The
        validity of the cookie is based on the cookie expiration time, which is specified in the policy configuration.
        For more information, see Duration-Based Session Stickiness in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; DuplicatePolicyNameException; TooManyPoliciesException
                InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_lb_cookie_stickiness_policy(body, request_options=request_options))

    def create_load_balancer_listeners(
        self,
        body: ActionCreateLoadBalancerListenersRequest | ActionCreateLoadBalancerListenersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates one or more listeners for the specified load balancer. If a listener with the specified port does not
        already exist, it is created; otherwise, the properties of the new listener must match the properties of the
        existing listener. For more information, see Listeners for Your Classic Load Balancer in the Classic Load
        Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; CertificateNotFoundException; DuplicateListenerException;
                UnsupportedProtocolException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_load_balancer_listeners(body, request_options=request_options))

    def delete_load_balancer_listeners(
        self,
        body: ActionDeleteLoadBalancerListenersRequest | ActionDeleteLoadBalancerListenersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified listeners from the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_load_balancer_listeners(body, request_options=request_options))

    def delete_shared_trust_store_association(
        self,
        body: ActionDeleteSharedTrustStoreAssociationRequest | ActionDeleteSharedTrustStoreAssociationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a shared trust store association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteAssociationSameAccountException; TrustStoreAssociationNotFoundException;
                TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_shared_trust_store_association(body, request_options=request_options)
        )

    def deregister_instances_from_load_balancer(
        self,
        body: ActionDeregisterInstancesFromLoadBalancerRequest | ActionDeregisterInstancesFromLoadBalancerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters the specified instances from the specified load balancer. After the instance is deregistered, it
        no longer receives traffic from the load balancer. You can use DescribeLoadBalancers to verify that the instance
        is deregistered from the load balancer. For more information, see Register or De-Register EC2 Instances in the
        Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; InvalidEndPointException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.deregister_instances_from_load_balancer(body, request_options=request_options)
        )

    def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the current Elastic Load Balancing resource limits for your Amazon Web Services account. For more
        information, see the following: Quotas for your Application Load Balancers Quotas for your Network Load
        Balancers Quotas for your Gateway Load Balancers

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_account_limits(body, request_options=request_options))

    def describe_capacity_reservation(
        self,
        body: ActionDescribeCapacityReservationRequest | ActionDescribeCapacityReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the capacity reservation status for the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_capacity_reservation(body, request_options=request_options))

    def describe_instance_health(
        self,
        body: ActionDescribeInstanceHealthRequest | ActionDescribeInstanceHealthRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the state of the specified instances with respect to the specified load balancer. If no instances
        are specified, the call describes the state of all instances that are currently registered with the load
        balancer. If instances are specified, their state is returned even if they are no longer registered with the
        load balancer. The state of terminated instances is not returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; InvalidEndPointException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_instance_health(body, request_options=request_options))

    def describe_listener_attributes(
        self,
        body: ActionDescribeListenerAttributesRequest | ActionDescribeListenerAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the attributes for the specified listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_listener_attributes(body, request_options=request_options))

    def describe_load_balancer_attributes(
        self,
        body: ActionDescribeLoadBalancerAttributesRequest | ActionDescribeLoadBalancerAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the attributes for the specified Application Load Balancer, Network Load Balancer, or Gateway Load
        Balancer. For more information, see the following: Load balancer attributes in the Application Load Balancers
        Guide Load balancer attributes in the Network Load Balancers Guide Load balancer attributes in the Gateway Load
        Balancers Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_load_balancer_attributes(body, request_options=request_options))

    def describe_load_balancer_policy_types(
        self,
        body: ActionDescribeLoadBalancerPolicyTypesRequest | ActionDescribeLoadBalancerPolicyTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified load balancer policy types or all load balancer policy types. The description of each
        type indicates how it can be used. For example, some policies can be used only with layer 7 listeners, some
        policies can be used only with layer 4 listeners, and some policies can be used only with your EC2 instances.
        You can use CreateLoadBalancerPolicy to create a policy configuration for any of these policy types. Then,
        depending on the policy type, use either SetLoadBalancerPoliciesOfListener or
        SetLoadBalancerPoliciesForBackendServer to set the policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PolicyTypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_load_balancer_policy_types(body, request_options=request_options)
        )

    def describe_ssl_policies(
        self,
        body: ActionDescribeSslPoliciesRequest | ActionDescribeSslPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified policies or all policies used for SSL negotiation. For more information, see Security
        policies in the Application Load Balancers Guide and Security policies in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SSLPolicyNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_ssl_policies(body, request_options=request_options))

    def describe_target_group_attributes(
        self,
        body: ActionDescribeTargetGroupAttributesRequest | ActionDescribeTargetGroupAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the attributes for the specified target group. For more information, see the following: Target
        group attributes in the Application Load Balancers Guide Target group attributes in the Network Load Balancers
        Guide Target group attributes in the Gateway Load Balancers Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TargetGroupNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_target_group_attributes(body, request_options=request_options))

    def describe_target_health(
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
        return unwrap(self._with_raw_response.describe_target_health(body, request_options=request_options))

    def describe_trust_store_associations(
        self,
        body: ActionDescribeTrustStoreAssociationsRequest | ActionDescribeTrustStoreAssociationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes all resources associated with the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_trust_store_associations(body, request_options=request_options))

    def disable_availability_zones_for_load_balancer(
        self,
        body: (
            ActionDisableAvailabilityZonesForLoadBalancerRequest
            | ActionDisableAvailabilityZonesForLoadBalancerRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified Availability Zones from the set of Availability Zones for the specified load balancer
        in EC2-Classic or a default VPC. For load balancers in a non-default VPC, use DetachLoadBalancerFromSubnets.
        There must be at least one Availability Zone registered with a load balancer at all times. After an Availability
        Zone is removed, all instances registered with the load balancer that are in the removed Availability Zone go
        into the OutOfService state. Then, the load balancer attempts to equally balance the traffic among its remaining
        Availability Zones. For more information, see Add or Remove Availability Zones in the Classic Load Balancers
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disable_availability_zones_for_load_balancer(body, request_options=request_options)
        )

    def enable_availability_zones_for_load_balancer(
        self,
        body: (
            ActionEnableAvailabilityZonesForLoadBalancerRequest
            | ActionEnableAvailabilityZonesForLoadBalancerRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified Availability Zones to the set of Availability Zones for the specified load balancer in
        EC2-Classic or a default VPC. For load balancers in a non-default VPC, use AttachLoadBalancerToSubnets. The load
        balancer evenly distributes requests across all its registered Availability Zones that contain instances. For
        more information, see Add or Remove Availability Zones in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.enable_availability_zones_for_load_balancer(body, request_options=request_options)
        )

    def get_resource_policy(
        self,
        body: ActionGetResourcePolicyRequest | ActionGetResourcePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the resource policy for a specified resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_resource_policy(body, request_options=request_options))

    def get_trust_store_ca_certificates_bundle(
        self,
        body: ActionGetTrustStoreCaCertificatesBundleRequest | ActionGetTrustStoreCaCertificatesBundleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the ca certificate bundle. This action returns a pre-signed S3 URI which is active for ten minutes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_trust_store_ca_certificates_bundle(body, request_options=request_options)
        )

    def get_trust_store_revocation_content(
        self,
        body: ActionGetTrustStoreRevocationContentRequest | ActionGetTrustStoreRevocationContentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the specified revocation file. This action returns a pre-signed S3 URI which is active for ten
        minutes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: RevocationIdNotFoundException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_trust_store_revocation_content(body, request_options=request_options))

    def modify_capacity_reservation(
        self,
        body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the capacity reservation of the specified load balancer. When modifying capacity reservation, you
        must include at least one MinimumLoadBalancerCapacity or ResetCapacityReservation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CapacityDecreaseRequestsLimitExceededException; CapacityReservationPendingException;
                CapacityUnitsLimitExceededException; InvalidConfigurationRequestException;
                LoadBalancerNotFoundException; OperationNotPermittedException InsufficientCapacityException
                PriorRequestNotCompleteException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_capacity_reservation(body, request_options=request_options))

    def modify_ip_pools(
        self,
        body: ActionModifyIpPoolsRequest | ActionModifyIpPoolsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """[Application Load Balancers] Modify the IP pool associated to a load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_ip_pools(body, request_options=request_options))

    def modify_listener_attributes(
        self,
        body: ActionModifyListenerAttributesRequest | ActionModifyListenerAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attributes of the specified listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; ListenerNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_listener_attributes(body, request_options=request_options))

    def modify_load_balancer_attributes2(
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
        return unwrap(self._with_raw_response.modify_load_balancer_attributes2(body, request_options=request_options))

    def modify_target_group_attributes(
        self,
        body: ActionModifyTargetGroupAttributesRequest | ActionModifyTargetGroupAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attributes of the specified target group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; TargetGroupNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_target_group_attributes(body, request_options=request_options))

    def register_instances_with_load_balancer(
        self,
        body: ActionRegisterInstancesWithLoadBalancerRequest | ActionRegisterInstancesWithLoadBalancerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified instances to the specified load balancer. The instance must be a running instance in the
        same network as the load balancer (EC2-Classic or the same VPC). If you have EC2-Classic instances and a load
        balancer in a VPC with ClassicLink enabled, you can link the EC2-Classic instances to that VPC and then register
        the linked EC2-Classic instances with the load balancer in the VPC. Note that RegisterInstanceWithLoadBalancer
        completes when the request has been registered. Instance registration takes a little time to complete. To check
        the state of the registered instances, use DescribeLoadBalancers or DescribeInstanceHealth. After the instance
        is registered, it starts receiving traffic and requests from the load balancer. Any instance that is not in one
        of the Availability Zones registered for the load balancer is moved to the OutOfService state. If an
        Availability Zone is added to the load balancer later, any instances registered with the load balancer move to
        the InService state. To deregister instances from a load balancer, use DeregisterInstancesFromLoadBalancer. For
        more information, see Register or De-Register EC2 Instances in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; InvalidEndPointException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.register_instances_with_load_balancer(body, request_options=request_options)
        )

    def set_ip_address_type(
        self,
        body: ActionSetIpAddressTypeRequest | ActionSetIpAddressTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the type of IP addresses used by the subnets of the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; InvalidSubnetException; LoadBalancerNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_ip_address_type(body, request_options=request_options))

    def set_load_balancer_listener_ssl_certificate(
        self,
        body: (
            ActionSetLoadBalancerListenerSslCertificateRequest | ActionSetLoadBalancerListenerSslCertificateRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the certificate that terminates the specified listener's SSL connections. The specified certificate
        replaces any prior certificate that was used on the same load balancer and port. For more information about
        updating your SSL certificate, see Replace the SSL Certificate for Your Load Balancer in the Classic Load
        Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; CertificateNotFoundException; ListenerNotFoundException;
                UnsupportedProtocolException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.set_load_balancer_listener_ssl_certificate(body, request_options=request_options)
        )

    def set_load_balancer_policies_of_listener(
        self,
        body: ActionSetLoadBalancerPoliciesOfListenerRequest | ActionSetLoadBalancerPoliciesOfListenerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the current set of policies for the specified load balancer port with the specified set of policies.
        To enable back-end server authentication, use SetLoadBalancerPoliciesForBackendServer. For more information
        about setting policies, see Update the SSL Negotiation Configuration, Duration-Based Session Stickiness, and
        Application-Controlled Session Stickiness in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; ListenerNotFoundException; PolicyNotFoundException
                InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.set_load_balancer_policies_of_listener(body, request_options=request_options)
        )

    def set_rule_priorities(
        self,
        body: ActionSetRulePrioritiesRequest | ActionSetRulePrioritiesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the priorities of the specified rules. You can reorder the rules as long as there are no priority
        conflicts in the new order. Any existing rules that you do not specify retain their current priority.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotPermittedException; PriorityInUseException; RuleNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.set_rule_priorities(body, request_options=request_options))

    def set_security_groups(
        self,
        body: ActionSetSecurityGroupsRequest | ActionSetSecurityGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified security groups with the specified Application Load Balancer or Network Load
        Balancer. The specified security groups override the previously associated security groups. You can't perform
        this operation on a Network Load Balancer unless you specified a security group for the load balancer when you
        created it. You can't associate a security group with a Gateway Load Balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; InvalidSecurityGroupException; LoadBalancerNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_security_groups(body, request_options=request_options))

    def set_subnets(
        self,
        body: ActionSetSubnetsRequest | ActionSetSubnetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the Availability Zones for the specified public subnets for the specified Application Load Balancer,
        Network Load Balancer or Gateway Load Balancer. The specified subnets replace the previously enabled subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AllocationIdNotFoundException; AvailabilityZoneNotSupportedException;
                CapacityReservationPendingException; InvalidConfigurationRequestException; InvalidSubnetException;
                LoadBalancerNotFoundException; SubnetNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_subnets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def apply_security_groups_to_load_balancer(
        self,
        body: ActionApplySecurityGroupsToLoadBalancerRequest | ActionApplySecurityGroupsToLoadBalancerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates one or more security groups with your load balancer in a virtual private cloud (VPC). The
        specified security groups override the previously associated security groups. For more information, see Security
        Groups for Load Balancers in a VPC in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; InvalidSecurityGroupException InvalidConfigurationRequestException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.apply_security_groups_to_load_balancer(body, request_options=request_options)
        )

    async def configure_health_check(
        self,
        body: ActionConfigureHealthCheckRequest | ActionConfigureHealthCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Specifies the health check settings to use when evaluating the health state of your EC2 instances. For more
        information, see Configure Health Checks for Your Load Balancer in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.configure_health_check(body, request_options=request_options))

    async def create_app_cookie_stickiness_policy(
        self,
        body: ActionCreateAppCookieStickinessPolicyRequest | ActionCreateAppCookieStickinessPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a stickiness policy with sticky session lifetimes that follow that of an application-generated
        cookie. This policy can be associated only with HTTP/HTTPS listeners. This policy is similar to the policy
        created by CreateLBCookieStickinessPolicy, except that the lifetime of the special Elastic Load Balancing
        cookie, AWSELB, follows the lifetime of the application-generated cookie specified in the policy configuration.
        The load balancer only inserts a new stickiness cookie when the application response includes a new application
        cookie. If the application cookie is explicitly removed or expires, the session stops being sticky until a new
        application cookie is issued. For more information, see Application-Controlled Session Stickiness in the Classic
        Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; DuplicatePolicyNameException; TooManyPoliciesException
                InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_app_cookie_stickiness_policy(body, request_options=request_options)
        )

    async def create_lb_cookie_stickiness_policy(
        self,
        body: ActionCreateLbCookieStickinessPolicyRequest | ActionCreateLbCookieStickinessPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a stickiness policy with sticky session lifetimes controlled by the lifetime of the browser
        (user-agent) or a specified expiration period. This policy can be associated only with HTTP/HTTPS listeners.
        When a load balancer implements this policy, the load balancer uses a special cookie to track the instance for
        each request. When the load balancer receives a request, it first checks to see if this cookie is present in the
        request. If so, the load balancer sends the request to the application server specified in the cookie. If not,
        the load balancer sends the request to a server that is chosen based on the existing load-balancing algorithm. A
        cookie is inserted into the response for binding subsequent requests from the same user to that server. The
        validity of the cookie is based on the cookie expiration time, which is specified in the policy configuration.
        For more information, see Duration-Based Session Stickiness in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; DuplicatePolicyNameException; TooManyPoliciesException
                InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_lb_cookie_stickiness_policy(body, request_options=request_options)
        )

    async def create_load_balancer_listeners(
        self,
        body: ActionCreateLoadBalancerListenersRequest | ActionCreateLoadBalancerListenersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates one or more listeners for the specified load balancer. If a listener with the specified port does not
        already exist, it is created; otherwise, the properties of the new listener must match the properties of the
        existing listener. For more information, see Listeners for Your Classic Load Balancer in the Classic Load
        Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; CertificateNotFoundException; DuplicateListenerException;
                UnsupportedProtocolException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_load_balancer_listeners(body, request_options=request_options)
        )

    async def delete_load_balancer_listeners(
        self,
        body: ActionDeleteLoadBalancerListenersRequest | ActionDeleteLoadBalancerListenersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified listeners from the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_load_balancer_listeners(body, request_options=request_options)
        )

    async def delete_shared_trust_store_association(
        self,
        body: ActionDeleteSharedTrustStoreAssociationRequest | ActionDeleteSharedTrustStoreAssociationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a shared trust store association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteAssociationSameAccountException; TrustStoreAssociationNotFoundException;
                TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_shared_trust_store_association(body, request_options=request_options)
        )

    async def deregister_instances_from_load_balancer(
        self,
        body: ActionDeregisterInstancesFromLoadBalancerRequest | ActionDeregisterInstancesFromLoadBalancerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deregisters the specified instances from the specified load balancer. After the instance is deregistered, it
        no longer receives traffic from the load balancer. You can use DescribeLoadBalancers to verify that the instance
        is deregistered from the load balancer. For more information, see Register or De-Register EC2 Instances in the
        Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; InvalidEndPointException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_instances_from_load_balancer(body, request_options=request_options)
        )

    async def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the current Elastic Load Balancing resource limits for your Amazon Web Services account. For more
        information, see the following: Quotas for your Application Load Balancers Quotas for your Network Load
        Balancers Quotas for your Gateway Load Balancers

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_account_limits(body, request_options=request_options))

    async def describe_capacity_reservation(
        self,
        body: ActionDescribeCapacityReservationRequest | ActionDescribeCapacityReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the capacity reservation status for the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_capacity_reservation(body, request_options=request_options)
        )

    async def describe_instance_health(
        self,
        body: ActionDescribeInstanceHealthRequest | ActionDescribeInstanceHealthRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the state of the specified instances with respect to the specified load balancer. If no instances
        are specified, the call describes the state of all instances that are currently registered with the load
        balancer. If instances are specified, their state is returned even if they are no longer registered with the
        load balancer. The state of terminated instances is not returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; InvalidEndPointException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_instance_health(body, request_options=request_options))

    async def describe_listener_attributes(
        self,
        body: ActionDescribeListenerAttributesRequest | ActionDescribeListenerAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the attributes for the specified listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ListenerNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_listener_attributes(body, request_options=request_options))

    async def describe_load_balancer_attributes(
        self,
        body: ActionDescribeLoadBalancerAttributesRequest | ActionDescribeLoadBalancerAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the attributes for the specified Application Load Balancer, Network Load Balancer, or Gateway Load
        Balancer. For more information, see the following: Load balancer attributes in the Application Load Balancers
        Guide Load balancer attributes in the Network Load Balancers Guide Load balancer attributes in the Gateway Load
        Balancers Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_load_balancer_attributes(body, request_options=request_options)
        )

    async def describe_load_balancer_policy_types(
        self,
        body: ActionDescribeLoadBalancerPolicyTypesRequest | ActionDescribeLoadBalancerPolicyTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified load balancer policy types or all load balancer policy types. The description of each
        type indicates how it can be used. For example, some policies can be used only with layer 7 listeners, some
        policies can be used only with layer 4 listeners, and some policies can be used only with your EC2 instances.
        You can use CreateLoadBalancerPolicy to create a policy configuration for any of these policy types. Then,
        depending on the policy type, use either SetLoadBalancerPoliciesOfListener or
        SetLoadBalancerPoliciesForBackendServer to set the policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PolicyTypeNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_load_balancer_policy_types(body, request_options=request_options)
        )

    async def describe_ssl_policies(
        self,
        body: ActionDescribeSslPoliciesRequest | ActionDescribeSslPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified policies or all policies used for SSL negotiation. For more information, see Security
        policies in the Application Load Balancers Guide and Security policies in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SSLPolicyNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_ssl_policies(body, request_options=request_options))

    async def describe_target_group_attributes(
        self,
        body: ActionDescribeTargetGroupAttributesRequest | ActionDescribeTargetGroupAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the attributes for the specified target group. For more information, see the following: Target
        group attributes in the Application Load Balancers Guide Target group attributes in the Network Load Balancers
        Guide Target group attributes in the Gateway Load Balancers Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TargetGroupNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_target_group_attributes(body, request_options=request_options)
        )

    async def describe_target_health(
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
        return unwrap(await self._with_raw_response.describe_target_health(body, request_options=request_options))

    async def describe_trust_store_associations(
        self,
        body: ActionDescribeTrustStoreAssociationsRequest | ActionDescribeTrustStoreAssociationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes all resources associated with the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_trust_store_associations(body, request_options=request_options)
        )

    async def disable_availability_zones_for_load_balancer(
        self,
        body: (
            ActionDisableAvailabilityZonesForLoadBalancerRequest
            | ActionDisableAvailabilityZonesForLoadBalancerRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified Availability Zones from the set of Availability Zones for the specified load balancer
        in EC2-Classic or a default VPC. For load balancers in a non-default VPC, use DetachLoadBalancerFromSubnets.
        There must be at least one Availability Zone registered with a load balancer at all times. After an Availability
        Zone is removed, all instances registered with the load balancer that are in the removed Availability Zone go
        into the OutOfService state. Then, the load balancer attempts to equally balance the traffic among its remaining
        Availability Zones. For more information, see Add or Remove Availability Zones in the Classic Load Balancers
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_availability_zones_for_load_balancer(
                body, request_options=request_options
            ),
        )

    async def enable_availability_zones_for_load_balancer(
        self,
        body: (
            ActionEnableAvailabilityZonesForLoadBalancerRequest
            | ActionEnableAvailabilityZonesForLoadBalancerRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified Availability Zones to the set of Availability Zones for the specified load balancer in
        EC2-Classic or a default VPC. For load balancers in a non-default VPC, use AttachLoadBalancerToSubnets. The load
        balancer evenly distributes requests across all its registered Availability Zones that contain instances. For
        more information, see Add or Remove Availability Zones in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_availability_zones_for_load_balancer(
                body, request_options=request_options
            ),
        )

    async def get_resource_policy(
        self,
        body: ActionGetResourcePolicyRequest | ActionGetResourcePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the resource policy for a specified resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_resource_policy(body, request_options=request_options))

    async def get_trust_store_ca_certificates_bundle(
        self,
        body: ActionGetTrustStoreCaCertificatesBundleRequest | ActionGetTrustStoreCaCertificatesBundleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the ca certificate bundle. This action returns a pre-signed S3 URI which is active for ten minutes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_trust_store_ca_certificates_bundle(body, request_options=request_options)
        )

    async def get_trust_store_revocation_content(
        self,
        body: ActionGetTrustStoreRevocationContentRequest | ActionGetTrustStoreRevocationContentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the specified revocation file. This action returns a pre-signed S3 URI which is active for ten
        minutes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: RevocationIdNotFoundException; TrustStoreNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_trust_store_revocation_content(body, request_options=request_options)
        )

    async def modify_capacity_reservation(
        self,
        body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the capacity reservation of the specified load balancer. When modifying capacity reservation, you
        must include at least one MinimumLoadBalancerCapacity or ResetCapacityReservation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CapacityDecreaseRequestsLimitExceededException; CapacityReservationPendingException;
                CapacityUnitsLimitExceededException; InvalidConfigurationRequestException;
                LoadBalancerNotFoundException; OperationNotPermittedException InsufficientCapacityException
                PriorRequestNotCompleteException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_capacity_reservation(body, request_options=request_options))

    async def modify_ip_pools(
        self,
        body: ActionModifyIpPoolsRequest | ActionModifyIpPoolsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """[Application Load Balancers] Modify the IP pool associated to a load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LoadBalancerNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_ip_pools(body, request_options=request_options))

    async def modify_listener_attributes(
        self,
        body: ActionModifyListenerAttributesRequest | ActionModifyListenerAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attributes of the specified listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; ListenerNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_listener_attributes(body, request_options=request_options))

    async def modify_load_balancer_attributes2(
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
            await self._with_raw_response.modify_load_balancer_attributes2(body, request_options=request_options)
        )

    async def modify_target_group_attributes(
        self,
        body: ActionModifyTargetGroupAttributesRequest | ActionModifyTargetGroupAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attributes of the specified target group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; TargetGroupNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_target_group_attributes(body, request_options=request_options)
        )

    async def register_instances_with_load_balancer(
        self,
        body: ActionRegisterInstancesWithLoadBalancerRequest | ActionRegisterInstancesWithLoadBalancerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds the specified instances to the specified load balancer. The instance must be a running instance in the
        same network as the load balancer (EC2-Classic or the same VPC). If you have EC2-Classic instances and a load
        balancer in a VPC with ClassicLink enabled, you can link the EC2-Classic instances to that VPC and then register
        the linked EC2-Classic instances with the load balancer in the VPC. Note that RegisterInstanceWithLoadBalancer
        completes when the request has been registered. Instance registration takes a little time to complete. To check
        the state of the registered instances, use DescribeLoadBalancers or DescribeInstanceHealth. After the instance
        is registered, it starts receiving traffic and requests from the load balancer. Any instance that is not in one
        of the Availability Zones registered for the load balancer is moved to the OutOfService state. If an
        Availability Zone is added to the load balancer later, any instances registered with the load balancer move to
        the InService state. To deregister instances from a load balancer, use DeregisterInstancesFromLoadBalancer. For
        more information, see Register or De-Register EC2 Instances in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; InvalidEndPointException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.register_instances_with_load_balancer(body, request_options=request_options)
        )

    async def set_ip_address_type(
        self,
        body: ActionSetIpAddressTypeRequest | ActionSetIpAddressTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the type of IP addresses used by the subnets of the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; InvalidSubnetException; LoadBalancerNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_ip_address_type(body, request_options=request_options))

    async def set_load_balancer_listener_ssl_certificate(
        self,
        body: (
            ActionSetLoadBalancerListenerSslCertificateRequest | ActionSetLoadBalancerListenerSslCertificateRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the certificate that terminates the specified listener's SSL connections. The specified certificate
        replaces any prior certificate that was used on the same load balancer and port. For more information about
        updating your SSL certificate, see Replace the SSL Certificate for Your Load Balancer in the Classic Load
        Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; CertificateNotFoundException; ListenerNotFoundException;
                UnsupportedProtocolException InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_load_balancer_listener_ssl_certificate(
                body, request_options=request_options
            ),
        )

    async def set_load_balancer_policies_of_listener(
        self,
        body: ActionSetLoadBalancerPoliciesOfListenerRequest | ActionSetLoadBalancerPoliciesOfListenerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the current set of policies for the specified load balancer port with the specified set of policies.
        To enable back-end server authentication, use SetLoadBalancerPoliciesForBackendServer. For more information
        about setting policies, see Update the SSL Negotiation Configuration, Duration-Based Session Stickiness, and
        Application-Controlled Session Stickiness in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessPointNotFoundException; ListenerNotFoundException; PolicyNotFoundException
                InvalidConfigurationRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_load_balancer_policies_of_listener(body, request_options=request_options)
        )

    async def set_rule_priorities(
        self,
        body: ActionSetRulePrioritiesRequest | ActionSetRulePrioritiesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the priorities of the specified rules. You can reorder the rules as long as there are no priority
        conflicts in the new order. Any existing rules that you do not specify retain their current priority.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: OperationNotPermittedException; PriorityInUseException; RuleNotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.set_rule_priorities(body, request_options=request_options))

    async def set_security_groups(
        self,
        body: ActionSetSecurityGroupsRequest | ActionSetSecurityGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates the specified security groups with the specified Application Load Balancer or Network Load
        Balancer. The specified security groups override the previously associated security groups. You can't perform
        this operation on a Network Load Balancer unless you specified a security group for the load balancer when you
        created it. You can't associate a security group with a Gateway Load Balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRequestException; InvalidSecurityGroupException; LoadBalancerNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_security_groups(body, request_options=request_options))

    async def set_subnets(
        self,
        body: ActionSetSubnetsRequest | ActionSetSubnetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the Availability Zones for the specified public subnets for the specified Application Load Balancer,
        Network Load Balancer or Gateway Load Balancer. The specified subnets replace the previously enabled subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AllocationIdNotFoundException; AvailabilityZoneNotSupportedException;
                CapacityReservationPendingException; InvalidConfigurationRequestException; InvalidSubnetException;
                LoadBalancerNotFoundException; SubnetNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_subnets(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def apply_security_groups_to_load_balancer(
        self,
        body: ActionApplySecurityGroupsToLoadBalancerRequest | ActionApplySecurityGroupsToLoadBalancerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ApplySecurityGroupsToLoadBalancerErrorBody]:
        """Associates one or more security groups with your load balancer in a virtual private cloud (VPC). The
        specified security groups override the previously associated security groups. For more information, see Security
        Groups for Load Balancers in a VPC in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ApplySecurityGroupsToLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionApplySecurityGroupsToLoadBalancerRequest | ActionApplySecurityGroupsToLoadBalancerRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=apply_security_groups_to_load_balancer_error_mapper,
            request_options=request_options,
        )

    def configure_health_check(
        self,
        body: ActionConfigureHealthCheckRequest | ActionConfigureHealthCheckRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ConfigureHealthCheckErrorBody]:
        """Specifies the health check settings to use when evaluating the health state of your EC2 instances. For more
        information, see Configure Health Checks for Your Load Balancer in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ConfigureHealthCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionConfigureHealthCheckRequest | ActionConfigureHealthCheckRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=configure_health_check_error_mapper,
            request_options=request_options,
        )

    def create_app_cookie_stickiness_policy(
        self,
        body: ActionCreateAppCookieStickinessPolicyRequest | ActionCreateAppCookieStickinessPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAppCookieStickinessPolicyErrorBody]:
        """Generates a stickiness policy with sticky session lifetimes that follow that of an application-generated
        cookie. This policy can be associated only with HTTP/HTTPS listeners. This policy is similar to the policy
        created by CreateLBCookieStickinessPolicy, except that the lifetime of the special Elastic Load Balancing
        cookie, AWSELB, follows the lifetime of the application-generated cookie specified in the policy configuration.
        The load balancer only inserts a new stickiness cookie when the application response includes a new application
        cookie. If the application cookie is explicitly removed or expires, the session stops being sticky until a new
        application cookie is issued. For more information, see Application-Controlled Session Stickiness in the Classic
        Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateAppCookieStickinessPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateAppCookieStickinessPolicyRequest | ActionCreateAppCookieStickinessPolicyRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_app_cookie_stickiness_policy_error_mapper,
            request_options=request_options,
        )

    def create_lb_cookie_stickiness_policy(
        self,
        body: ActionCreateLbCookieStickinessPolicyRequest | ActionCreateLbCookieStickinessPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLbCookieStickinessPolicyErrorBody]:
        """Generates a stickiness policy with sticky session lifetimes controlled by the lifetime of the browser
        (user-agent) or a specified expiration period. This policy can be associated only with HTTP/HTTPS listeners.
        When a load balancer implements this policy, the load balancer uses a special cookie to track the instance for
        each request. When the load balancer receives a request, it first checks to see if this cookie is present in the
        request. If so, the load balancer sends the request to the application server specified in the cookie. If not,
        the load balancer sends the request to a server that is chosen based on the existing load-balancing algorithm. A
        cookie is inserted into the response for binding subsequent requests from the same user to that server. The
        validity of the cookie is based on the cookie expiration time, which is specified in the policy configuration.
        For more information, see Duration-Based Session Stickiness in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLBCookieStickinessPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLbCookieStickinessPolicyRequest | ActionCreateLbCookieStickinessPolicyRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_lb_cookie_stickiness_policy_error_mapper,
            request_options=request_options,
        )

    def create_load_balancer_listeners(
        self,
        body: ActionCreateLoadBalancerListenersRequest | ActionCreateLoadBalancerListenersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoadBalancerListenersErrorBody]:
        """Creates one or more listeners for the specified load balancer. If a listener with the specified port does not
        already exist, it is created; otherwise, the properties of the new listener must match the properties of the
        existing listener. For more information, see Listeners for Your Classic Load Balancer in the Classic Load
        Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLoadBalancerListeners"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLoadBalancerListenersRequest | ActionCreateLoadBalancerListenersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_load_balancer_listeners_error_mapper,
            request_options=request_options,
        )

    def delete_load_balancer_listeners(
        self,
        body: ActionDeleteLoadBalancerListenersRequest | ActionDeleteLoadBalancerListenersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoadBalancerListenersErrorBody]:
        """Deletes the specified listeners from the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLoadBalancerListeners"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLoadBalancerListenersRequest | ActionDeleteLoadBalancerListenersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_load_balancer_listeners_error_mapper,
            request_options=request_options,
        )

    def delete_shared_trust_store_association(
        self,
        body: ActionDeleteSharedTrustStoreAssociationRequest | ActionDeleteSharedTrustStoreAssociationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSharedTrustStoreAssociationErrorBody]:
        """Deletes a shared trust store association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSharedTrustStoreAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDeleteSharedTrustStoreAssociationRequest | ActionDeleteSharedTrustStoreAssociationRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_shared_trust_store_association_error_mapper,
            request_options=request_options,
        )

    def deregister_instances_from_load_balancer(
        self,
        body: ActionDeregisterInstancesFromLoadBalancerRequest | ActionDeregisterInstancesFromLoadBalancerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterInstancesFromLoadBalancerErrorBody]:
        """Deregisters the specified instances from the specified load balancer. After the instance is deregistered, it
        no longer receives traffic from the load balancer. You can use DescribeLoadBalancers to verify that the instance
        is deregistered from the load balancer. For more information, see Register or De-Register EC2 Instances in the
        Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeregisterInstancesFromLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeregisterInstancesFromLoadBalancerRequest
                        | ActionDeregisterInstancesFromLoadBalancerRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_instances_from_load_balancer_error_mapper,
            request_options=request_options,
        )

    def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the current Elastic Load Balancing resource limits for your Amazon Web Services account. For more
        information, see the following: Quotas for your Application Load Balancers Quotas for your Network Load
        Balancers Quotas for your Gateway Load Balancers

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAccountLimits"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_capacity_reservation(
        self,
        body: ActionDescribeCapacityReservationRequest | ActionDescribeCapacityReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCapacityReservationErrorBody]:
        """Describes the capacity reservation status for the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCapacityReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCapacityReservationRequest | ActionDescribeCapacityReservationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    def describe_instance_health(
        self,
        body: ActionDescribeInstanceHealthRequest | ActionDescribeInstanceHealthRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeInstanceHealthErrorBody]:
        """Describes the state of the specified instances with respect to the specified load balancer. If no instances
        are specified, the call describes the state of all instances that are currently registered with the load
        balancer. If instances are specified, their state is returned even if they are no longer registered with the
        load balancer. The state of terminated instances is not returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceHealth"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInstanceHealthRequest | ActionDescribeInstanceHealthRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_instance_health_error_mapper,
            request_options=request_options,
        )

    def describe_listener_attributes(
        self,
        body: ActionDescribeListenerAttributesRequest | ActionDescribeListenerAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeListenerAttributesErrorBody]:
        """Describes the attributes for the specified listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeListenerAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeListenerAttributesRequest | ActionDescribeListenerAttributesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_listener_attributes_error_mapper,
            request_options=request_options,
        )

    def describe_load_balancer_attributes(
        self,
        body: ActionDescribeLoadBalancerAttributesRequest | ActionDescribeLoadBalancerAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancerAttributesErrorBody]:
        """Describes the attributes for the specified Application Load Balancer, Network Load Balancer, or Gateway Load
        Balancer. For more information, see the following: Load balancer attributes in the Application Load Balancers
        Guide Load balancer attributes in the Network Load Balancers Guide Load balancer attributes in the Gateway Load
        Balancers Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancerAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLoadBalancerAttributesRequest | ActionDescribeLoadBalancerAttributesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_load_balancer_attributes_error_mapper,
            request_options=request_options,
        )

    def describe_load_balancer_policy_types(
        self,
        body: ActionDescribeLoadBalancerPolicyTypesRequest | ActionDescribeLoadBalancerPolicyTypesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancerPolicyTypesErrorBody]:
        """Describes the specified load balancer policy types or all load balancer policy types. The description of each
        type indicates how it can be used. For example, some policies can be used only with layer 7 listeners, some
        policies can be used only with layer 4 listeners, and some policies can be used only with your EC2 instances.
        You can use CreateLoadBalancerPolicy to create a policy configuration for any of these policy types. Then,
        depending on the policy type, use either SetLoadBalancerPoliciesOfListener or
        SetLoadBalancerPoliciesForBackendServer to set the policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancerPolicyTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLoadBalancerPolicyTypesRequest | ActionDescribeLoadBalancerPolicyTypesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_load_balancer_policy_types_error_mapper,
            request_options=request_options,
        )

    def describe_ssl_policies(
        self,
        body: ActionDescribeSslPoliciesRequest | ActionDescribeSslPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSslPoliciesErrorBody]:
        """Describes the specified policies or all policies used for SSL negotiation. For more information, see Security
        policies in the Application Load Balancers Guide and Security policies in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSSLPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSslPoliciesRequest | ActionDescribeSslPoliciesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_ssl_policies_error_mapper,
            request_options=request_options,
        )

    def describe_target_group_attributes(
        self,
        body: ActionDescribeTargetGroupAttributesRequest | ActionDescribeTargetGroupAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTargetGroupAttributesErrorBody]:
        """Describes the attributes for the specified target group. For more information, see the following: Target
        group attributes in the Application Load Balancers Guide Target group attributes in the Network Load Balancers
        Guide Target group attributes in the Gateway Load Balancers Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTargetGroupAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTargetGroupAttributesRequest | ActionDescribeTargetGroupAttributesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_target_group_attributes_error_mapper,
            request_options=request_options,
        )

    def describe_target_health(
        self,
        body: ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTargetHealthErrorBody]:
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
            error_mapper=describe_target_health_error_mapper,
            request_options=request_options,
        )

    def describe_trust_store_associations(
        self,
        body: ActionDescribeTrustStoreAssociationsRequest | ActionDescribeTrustStoreAssociationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTrustStoreAssociationsErrorBody]:
        """Describes all resources associated with the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrustStoreAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrustStoreAssociationsRequest | ActionDescribeTrustStoreAssociationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_trust_store_associations_error_mapper,
            request_options=request_options,
        )

    def disable_availability_zones_for_load_balancer(
        self,
        body: (
            ActionDisableAvailabilityZonesForLoadBalancerRequest
            | ActionDisableAvailabilityZonesForLoadBalancerRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableAvailabilityZonesForLoadBalancerErrorBody]:
        """Removes the specified Availability Zones from the set of Availability Zones for the specified load balancer
        in EC2-Classic or a default VPC. For load balancers in a non-default VPC, use DetachLoadBalancerFromSubnets.
        There must be at least one Availability Zone registered with a load balancer at all times. After an Availability
        Zone is removed, all instances registered with the load balancer that are in the removed Availability Zone go
        into the OutOfService state. Then, the load balancer attempts to equally balance the traffic among its remaining
        Availability Zones. For more information, see Add or Remove Availability Zones in the Classic Load Balancers
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableAvailabilityZonesForLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisableAvailabilityZonesForLoadBalancerRequest
                        | ActionDisableAvailabilityZonesForLoadBalancerRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_availability_zones_for_load_balancer_error_mapper,
            request_options=request_options,
        )

    def enable_availability_zones_for_load_balancer(
        self,
        body: (
            ActionEnableAvailabilityZonesForLoadBalancerRequest
            | ActionEnableAvailabilityZonesForLoadBalancerRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableAvailabilityZonesForLoadBalancerErrorBody]:
        """Adds the specified Availability Zones to the set of Availability Zones for the specified load balancer in
        EC2-Classic or a default VPC. For load balancers in a non-default VPC, use AttachLoadBalancerToSubnets. The load
        balancer evenly distributes requests across all its registered Availability Zones that contain instances. For
        more information, see Add or Remove Availability Zones in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableAvailabilityZonesForLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableAvailabilityZonesForLoadBalancerRequest
                        | ActionEnableAvailabilityZonesForLoadBalancerRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_availability_zones_for_load_balancer_error_mapper,
            request_options=request_options,
        )

    def get_resource_policy(
        self,
        body: ActionGetResourcePolicyRequest | ActionGetResourcePolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourcePolicyErrorBody]:
        """Retrieves the resource policy for a specified resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetResourcePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetResourcePolicyRequest | ActionGetResourcePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    def get_trust_store_ca_certificates_bundle(
        self,
        body: ActionGetTrustStoreCaCertificatesBundleRequest | ActionGetTrustStoreCaCertificatesBundleRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTrustStoreCaCertificatesBundleErrorBody]:
        """Retrieves the ca certificate bundle. This action returns a pre-signed S3 URI which is active for ten minutes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTrustStoreCaCertificatesBundle"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionGetTrustStoreCaCertificatesBundleRequest | ActionGetTrustStoreCaCertificatesBundleRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_trust_store_ca_certificates_bundle_error_mapper,
            request_options=request_options,
        )

    def get_trust_store_revocation_content(
        self,
        body: ActionGetTrustStoreRevocationContentRequest | ActionGetTrustStoreRevocationContentRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTrustStoreRevocationContentErrorBody]:
        """Retrieves the specified revocation file. This action returns a pre-signed S3 URI which is active for ten
        minutes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTrustStoreRevocationContent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetTrustStoreRevocationContentRequest | ActionGetTrustStoreRevocationContentRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_trust_store_revocation_content_error_mapper,
            request_options=request_options,
        )

    def modify_capacity_reservation(
        self,
        body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyCapacityReservationErrorBody]:
        """Modifies the capacity reservation of the specified load balancer. When modifying capacity reservation, you
        must include at least one MinimumLoadBalancerCapacity or ResetCapacityReservation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCapacityReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    def modify_ip_pools(
        self,
        body: ActionModifyIpPoolsRequest | ActionModifyIpPoolsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyIpPoolsErrorBody]:
        """[Application Load Balancers] Modify the IP pool associated to a load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpPools"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyIpPoolsRequest | ActionModifyIpPoolsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_ip_pools_error_mapper,
            request_options=request_options,
        )

    def modify_listener_attributes(
        self,
        body: ActionModifyListenerAttributesRequest | ActionModifyListenerAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyListenerAttributesErrorBody]:
        """Modifies the specified attributes of the specified listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyListenerAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyListenerAttributesRequest | ActionModifyListenerAttributesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_listener_attributes_error_mapper,
            request_options=request_options,
        )

    def modify_load_balancer_attributes2(
        self,
        body: ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyLoadBalancerAttributes2ErrorBody]:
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
            error_mapper=modify_load_balancer_attributes2_error_mapper,
            request_options=request_options,
        )

    def modify_target_group_attributes(
        self,
        body: ActionModifyTargetGroupAttributesRequest | ActionModifyTargetGroupAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyTargetGroupAttributesErrorBody]:
        """Modifies the specified attributes of the specified target group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTargetGroupAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyTargetGroupAttributesRequest | ActionModifyTargetGroupAttributesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_target_group_attributes_error_mapper,
            request_options=request_options,
        )

    def register_instances_with_load_balancer(
        self,
        body: ActionRegisterInstancesWithLoadBalancerRequest | ActionRegisterInstancesWithLoadBalancerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterInstancesWithLoadBalancerErrorBody]:
        """Adds the specified instances to the specified load balancer. The instance must be a running instance in the
        same network as the load balancer (EC2-Classic or the same VPC). If you have EC2-Classic instances and a load
        balancer in a VPC with ClassicLink enabled, you can link the EC2-Classic instances to that VPC and then register
        the linked EC2-Classic instances with the load balancer in the VPC. Note that RegisterInstanceWithLoadBalancer
        completes when the request has been registered. Instance registration takes a little time to complete. To check
        the state of the registered instances, use DescribeLoadBalancers or DescribeInstanceHealth. After the instance
        is registered, it starts receiving traffic and requests from the load balancer. Any instance that is not in one
        of the Availability Zones registered for the load balancer is moved to the OutOfService state. If an
        Availability Zone is added to the load balancer later, any instances registered with the load balancer move to
        the InService state. To deregister instances from a load balancer, use DeregisterInstancesFromLoadBalancer. For
        more information, see Register or De-Register EC2 Instances in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterInstancesWithLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionRegisterInstancesWithLoadBalancerRequest | ActionRegisterInstancesWithLoadBalancerRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_instances_with_load_balancer_error_mapper,
            request_options=request_options,
        )

    def set_ip_address_type(
        self,
        body: ActionSetIpAddressTypeRequest | ActionSetIpAddressTypeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetIpAddressTypeErrorBody]:
        """Sets the type of IP addresses used by the subnets of the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetIpAddressType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetIpAddressTypeRequest | ActionSetIpAddressTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_ip_address_type_error_mapper,
            request_options=request_options,
        )

    def set_load_balancer_listener_ssl_certificate(
        self,
        body: (
            ActionSetLoadBalancerListenerSslCertificateRequest | ActionSetLoadBalancerListenerSslCertificateRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetLoadBalancerListenerSslCertificateErrorBody]:
        """Sets the certificate that terminates the specified listener's SSL connections. The specified certificate
        replaces any prior certificate that was used on the same load balancer and port. For more information about
        updating your SSL certificate, see Replace the SSL Certificate for Your Load Balancer in the Classic Load
        Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetLoadBalancerListenerSSLCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionSetLoadBalancerListenerSslCertificateRequest
                        | ActionSetLoadBalancerListenerSslCertificateRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_load_balancer_listener_ssl_certificate_error_mapper,
            request_options=request_options,
        )

    def set_load_balancer_policies_of_listener(
        self,
        body: ActionSetLoadBalancerPoliciesOfListenerRequest | ActionSetLoadBalancerPoliciesOfListenerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetLoadBalancerPoliciesOfListenerErrorBody]:
        """Replaces the current set of policies for the specified load balancer port with the specified set of policies.
        To enable back-end server authentication, use SetLoadBalancerPoliciesForBackendServer. For more information
        about setting policies, see Update the SSL Negotiation Configuration, Duration-Based Session Stickiness, and
        Application-Controlled Session Stickiness in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetLoadBalancerPoliciesOfListener"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionSetLoadBalancerPoliciesOfListenerRequest | ActionSetLoadBalancerPoliciesOfListenerRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_load_balancer_policies_of_listener_error_mapper,
            request_options=request_options,
        )

    def set_rule_priorities(
        self,
        body: ActionSetRulePrioritiesRequest | ActionSetRulePrioritiesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetRulePrioritiesErrorBody]:
        """Sets the priorities of the specified rules. You can reorder the rules as long as there are no priority
        conflicts in the new order. Any existing rules that you do not specify retain their current priority.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetRulePriorities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetRulePrioritiesRequest | ActionSetRulePrioritiesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_rule_priorities_error_mapper,
            request_options=request_options,
        )

    def set_security_groups(
        self,
        body: ActionSetSecurityGroupsRequest | ActionSetSecurityGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetSecurityGroupsErrorBody]:
        """Associates the specified security groups with the specified Application Load Balancer or Network Load
        Balancer. The specified security groups override the previously associated security groups. You can't perform
        this operation on a Network Load Balancer unless you specified a security group for the load balancer when you
        created it. You can't associate a security group with a Gateway Load Balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetSecurityGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetSecurityGroupsRequest | ActionSetSecurityGroupsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_security_groups_error_mapper,
            request_options=request_options,
        )

    def set_subnets(
        self,
        body: ActionSetSubnetsRequest | ActionSetSubnetsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetSubnetsErrorBody]:
        """Enables the Availability Zones for the specified public subnets for the specified Application Load Balancer,
        Network Load Balancer or Gateway Load Balancer. The specified subnets replace the previously enabled subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetSubnets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetSubnetsRequest | ActionSetSubnetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_subnets_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def apply_security_groups_to_load_balancer(
        self,
        body: ActionApplySecurityGroupsToLoadBalancerRequest | ActionApplySecurityGroupsToLoadBalancerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ApplySecurityGroupsToLoadBalancerErrorBody]:
        """Associates one or more security groups with your load balancer in a virtual private cloud (VPC). The
        specified security groups override the previously associated security groups. For more information, see Security
        Groups for Load Balancers in a VPC in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ApplySecurityGroupsToLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionApplySecurityGroupsToLoadBalancerRequest | ActionApplySecurityGroupsToLoadBalancerRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=apply_security_groups_to_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def configure_health_check(
        self,
        body: ActionConfigureHealthCheckRequest | ActionConfigureHealthCheckRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ConfigureHealthCheckErrorBody]:
        """Specifies the health check settings to use when evaluating the health state of your EC2 instances. For more
        information, see Configure Health Checks for Your Load Balancer in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ConfigureHealthCheck"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionConfigureHealthCheckRequest | ActionConfigureHealthCheckRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=configure_health_check_error_mapper,
            request_options=request_options,
        )

    async def create_app_cookie_stickiness_policy(
        self,
        body: ActionCreateAppCookieStickinessPolicyRequest | ActionCreateAppCookieStickinessPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAppCookieStickinessPolicyErrorBody]:
        """Generates a stickiness policy with sticky session lifetimes that follow that of an application-generated
        cookie. This policy can be associated only with HTTP/HTTPS listeners. This policy is similar to the policy
        created by CreateLBCookieStickinessPolicy, except that the lifetime of the special Elastic Load Balancing
        cookie, AWSELB, follows the lifetime of the application-generated cookie specified in the policy configuration.
        The load balancer only inserts a new stickiness cookie when the application response includes a new application
        cookie. If the application cookie is explicitly removed or expires, the session stops being sticky until a new
        application cookie is issued. For more information, see Application-Controlled Session Stickiness in the Classic
        Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateAppCookieStickinessPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateAppCookieStickinessPolicyRequest | ActionCreateAppCookieStickinessPolicyRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_app_cookie_stickiness_policy_error_mapper,
            request_options=request_options,
        )

    async def create_lb_cookie_stickiness_policy(
        self,
        body: ActionCreateLbCookieStickinessPolicyRequest | ActionCreateLbCookieStickinessPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLbCookieStickinessPolicyErrorBody]:
        """Generates a stickiness policy with sticky session lifetimes controlled by the lifetime of the browser
        (user-agent) or a specified expiration period. This policy can be associated only with HTTP/HTTPS listeners.
        When a load balancer implements this policy, the load balancer uses a special cookie to track the instance for
        each request. When the load balancer receives a request, it first checks to see if this cookie is present in the
        request. If so, the load balancer sends the request to the application server specified in the cookie. If not,
        the load balancer sends the request to a server that is chosen based on the existing load-balancing algorithm. A
        cookie is inserted into the response for binding subsequent requests from the same user to that server. The
        validity of the cookie is based on the cookie expiration time, which is specified in the policy configuration.
        For more information, see Duration-Based Session Stickiness in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLBCookieStickinessPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLbCookieStickinessPolicyRequest | ActionCreateLbCookieStickinessPolicyRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_lb_cookie_stickiness_policy_error_mapper,
            request_options=request_options,
        )

    async def create_load_balancer_listeners(
        self,
        body: ActionCreateLoadBalancerListenersRequest | ActionCreateLoadBalancerListenersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateLoadBalancerListenersErrorBody]:
        """Creates one or more listeners for the specified load balancer. If a listener with the specified port does not
        already exist, it is created; otherwise, the properties of the new listener must match the properties of the
        existing listener. For more information, see Listeners for Your Classic Load Balancer in the Classic Load
        Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateLoadBalancerListeners"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateLoadBalancerListenersRequest | ActionCreateLoadBalancerListenersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_load_balancer_listeners_error_mapper,
            request_options=request_options,
        )

    async def delete_load_balancer_listeners(
        self,
        body: ActionDeleteLoadBalancerListenersRequest | ActionDeleteLoadBalancerListenersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLoadBalancerListenersErrorBody]:
        """Deletes the specified listeners from the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteLoadBalancerListeners"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteLoadBalancerListenersRequest | ActionDeleteLoadBalancerListenersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_load_balancer_listeners_error_mapper,
            request_options=request_options,
        )

    async def delete_shared_trust_store_association(
        self,
        body: ActionDeleteSharedTrustStoreAssociationRequest | ActionDeleteSharedTrustStoreAssociationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSharedTrustStoreAssociationErrorBody]:
        """Deletes a shared trust store association.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSharedTrustStoreAssociation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDeleteSharedTrustStoreAssociationRequest | ActionDeleteSharedTrustStoreAssociationRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_shared_trust_store_association_error_mapper,
            request_options=request_options,
        )

    async def deregister_instances_from_load_balancer(
        self,
        body: ActionDeregisterInstancesFromLoadBalancerRequest | ActionDeregisterInstancesFromLoadBalancerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterInstancesFromLoadBalancerErrorBody]:
        """Deregisters the specified instances from the specified load balancer. After the instance is deregistered, it
        no longer receives traffic from the load balancer. You can use DescribeLoadBalancers to verify that the instance
        is deregistered from the load balancer. For more information, see Register or De-Register EC2 Instances in the
        Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeregisterInstancesFromLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeregisterInstancesFromLoadBalancerRequest
                        | ActionDeregisterInstancesFromLoadBalancerRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_instances_from_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def describe_account_limits(
        self,
        body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the current Elastic Load Balancing resource limits for your Amazon Web Services account. For more
        information, see the following: Quotas for your Application Load Balancers Quotas for your Network Load
        Balancers Quotas for your Gateway Load Balancers

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAccountLimits"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_capacity_reservation(
        self,
        body: ActionDescribeCapacityReservationRequest | ActionDescribeCapacityReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCapacityReservationErrorBody]:
        """Describes the capacity reservation status for the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeCapacityReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeCapacityReservationRequest | ActionDescribeCapacityReservationRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    async def describe_instance_health(
        self,
        body: ActionDescribeInstanceHealthRequest | ActionDescribeInstanceHealthRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeInstanceHealthErrorBody]:
        """Describes the state of the specified instances with respect to the specified load balancer. If no instances
        are specified, the call describes the state of all instances that are currently registered with the load
        balancer. If instances are specified, their state is returned even if they are no longer registered with the
        load balancer. The state of terminated instances is not returned.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeInstanceHealth"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeInstanceHealthRequest | ActionDescribeInstanceHealthRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_instance_health_error_mapper,
            request_options=request_options,
        )

    async def describe_listener_attributes(
        self,
        body: ActionDescribeListenerAttributesRequest | ActionDescribeListenerAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeListenerAttributesErrorBody]:
        """Describes the attributes for the specified listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeListenerAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeListenerAttributesRequest | ActionDescribeListenerAttributesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_listener_attributes_error_mapper,
            request_options=request_options,
        )

    async def describe_load_balancer_attributes(
        self,
        body: ActionDescribeLoadBalancerAttributesRequest | ActionDescribeLoadBalancerAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancerAttributesErrorBody]:
        """Describes the attributes for the specified Application Load Balancer, Network Load Balancer, or Gateway Load
        Balancer. For more information, see the following: Load balancer attributes in the Application Load Balancers
        Guide Load balancer attributes in the Network Load Balancers Guide Load balancer attributes in the Gateway Load
        Balancers Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancerAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLoadBalancerAttributesRequest | ActionDescribeLoadBalancerAttributesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_load_balancer_attributes_error_mapper,
            request_options=request_options,
        )

    async def describe_load_balancer_policy_types(
        self,
        body: ActionDescribeLoadBalancerPolicyTypesRequest | ActionDescribeLoadBalancerPolicyTypesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeLoadBalancerPolicyTypesErrorBody]:
        """Describes the specified load balancer policy types or all load balancer policy types. The description of each
        type indicates how it can be used. For example, some policies can be used only with layer 7 listeners, some
        policies can be used only with layer 4 listeners, and some policies can be used only with your EC2 instances.
        You can use CreateLoadBalancerPolicy to create a policy configuration for any of these policy types. Then,
        depending on the policy type, use either SetLoadBalancerPoliciesOfListener or
        SetLoadBalancerPoliciesForBackendServer to set the policy.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeLoadBalancerPolicyTypes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeLoadBalancerPolicyTypesRequest | ActionDescribeLoadBalancerPolicyTypesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_load_balancer_policy_types_error_mapper,
            request_options=request_options,
        )

    async def describe_ssl_policies(
        self,
        body: ActionDescribeSslPoliciesRequest | ActionDescribeSslPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSslPoliciesErrorBody]:
        """Describes the specified policies or all policies used for SSL negotiation. For more information, see Security
        policies in the Application Load Balancers Guide and Security policies in the Network Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSSLPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSslPoliciesRequest | ActionDescribeSslPoliciesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_ssl_policies_error_mapper,
            request_options=request_options,
        )

    async def describe_target_group_attributes(
        self,
        body: ActionDescribeTargetGroupAttributesRequest | ActionDescribeTargetGroupAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTargetGroupAttributesErrorBody]:
        """Describes the attributes for the specified target group. For more information, see the following: Target
        group attributes in the Application Load Balancers Guide Target group attributes in the Network Load Balancers
        Guide Target group attributes in the Gateway Load Balancers Guide

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTargetGroupAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTargetGroupAttributesRequest | ActionDescribeTargetGroupAttributesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_target_group_attributes_error_mapper,
            request_options=request_options,
        )

    async def describe_target_health(
        self,
        body: ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTargetHealthErrorBody]:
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
            error_mapper=describe_target_health_error_mapper,
            request_options=request_options,
        )

    async def describe_trust_store_associations(
        self,
        body: ActionDescribeTrustStoreAssociationsRequest | ActionDescribeTrustStoreAssociationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTrustStoreAssociationsErrorBody]:
        """Describes all resources associated with the specified trust store.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTrustStoreAssociations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeTrustStoreAssociationsRequest | ActionDescribeTrustStoreAssociationsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_trust_store_associations_error_mapper,
            request_options=request_options,
        )

    async def disable_availability_zones_for_load_balancer(
        self,
        body: (
            ActionDisableAvailabilityZonesForLoadBalancerRequest
            | ActionDisableAvailabilityZonesForLoadBalancerRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableAvailabilityZonesForLoadBalancerErrorBody]:
        """Removes the specified Availability Zones from the set of Availability Zones for the specified load balancer
        in EC2-Classic or a default VPC. For load balancers in a non-default VPC, use DetachLoadBalancerFromSubnets.
        There must be at least one Availability Zone registered with a load balancer at all times. After an Availability
        Zone is removed, all instances registered with the load balancer that are in the removed Availability Zone go
        into the OutOfService state. Then, the load balancer attempts to equally balance the traffic among its remaining
        Availability Zones. For more information, see Add or Remove Availability Zones in the Classic Load Balancers
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableAvailabilityZonesForLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDisableAvailabilityZonesForLoadBalancerRequest
                        | ActionDisableAvailabilityZonesForLoadBalancerRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_availability_zones_for_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def enable_availability_zones_for_load_balancer(
        self,
        body: (
            ActionEnableAvailabilityZonesForLoadBalancerRequest
            | ActionEnableAvailabilityZonesForLoadBalancerRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableAvailabilityZonesForLoadBalancerErrorBody]:
        """Adds the specified Availability Zones to the set of Availability Zones for the specified load balancer in
        EC2-Classic or a default VPC. For load balancers in a non-default VPC, use AttachLoadBalancerToSubnets. The load
        balancer evenly distributes requests across all its registered Availability Zones that contain instances. For
        more information, see Add or Remove Availability Zones in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableAvailabilityZonesForLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionEnableAvailabilityZonesForLoadBalancerRequest
                        | ActionEnableAvailabilityZonesForLoadBalancerRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_availability_zones_for_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def get_resource_policy(
        self,
        body: ActionGetResourcePolicyRequest | ActionGetResourcePolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourcePolicyErrorBody]:
        """Retrieves the resource policy for a specified resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetResourcePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetResourcePolicyRequest | ActionGetResourcePolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_resource_policy_error_mapper,
            request_options=request_options,
        )

    async def get_trust_store_ca_certificates_bundle(
        self,
        body: ActionGetTrustStoreCaCertificatesBundleRequest | ActionGetTrustStoreCaCertificatesBundleRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTrustStoreCaCertificatesBundleErrorBody]:
        """Retrieves the ca certificate bundle. This action returns a pre-signed S3 URI which is active for ten minutes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTrustStoreCaCertificatesBundle"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionGetTrustStoreCaCertificatesBundleRequest | ActionGetTrustStoreCaCertificatesBundleRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_trust_store_ca_certificates_bundle_error_mapper,
            request_options=request_options,
        )

    async def get_trust_store_revocation_content(
        self,
        body: ActionGetTrustStoreRevocationContentRequest | ActionGetTrustStoreRevocationContentRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTrustStoreRevocationContentErrorBody]:
        """Retrieves the specified revocation file. This action returns a pre-signed S3 URI which is active for ten
        minutes.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetTrustStoreRevocationContent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetTrustStoreRevocationContentRequest | ActionGetTrustStoreRevocationContentRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_trust_store_revocation_content_error_mapper,
            request_options=request_options,
        )

    async def modify_capacity_reservation(
        self,
        body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyCapacityReservationErrorBody]:
        """Modifies the capacity reservation of the specified load balancer. When modifying capacity reservation, you
        must include at least one MinimumLoadBalancerCapacity or ResetCapacityReservation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyCapacityReservation"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_capacity_reservation_error_mapper,
            request_options=request_options,
        )

    async def modify_ip_pools(
        self,
        body: ActionModifyIpPoolsRequest | ActionModifyIpPoolsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyIpPoolsErrorBody]:
        """[Application Load Balancers] Modify the IP pool associated to a load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpPools"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionModifyIpPoolsRequest | ActionModifyIpPoolsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_ip_pools_error_mapper,
            request_options=request_options,
        )

    async def modify_listener_attributes(
        self,
        body: ActionModifyListenerAttributesRequest | ActionModifyListenerAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyListenerAttributesErrorBody]:
        """Modifies the specified attributes of the specified listener.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyListenerAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyListenerAttributesRequest | ActionModifyListenerAttributesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_listener_attributes_error_mapper,
            request_options=request_options,
        )

    async def modify_load_balancer_attributes2(
        self,
        body: ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyLoadBalancerAttributes2ErrorBody]:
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
            error_mapper=modify_load_balancer_attributes2_error_mapper,
            request_options=request_options,
        )

    async def modify_target_group_attributes(
        self,
        body: ActionModifyTargetGroupAttributesRequest | ActionModifyTargetGroupAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyTargetGroupAttributesErrorBody]:
        """Modifies the specified attributes of the specified target group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyTargetGroupAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyTargetGroupAttributesRequest | ActionModifyTargetGroupAttributesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_target_group_attributes_error_mapper,
            request_options=request_options,
        )

    async def register_instances_with_load_balancer(
        self,
        body: ActionRegisterInstancesWithLoadBalancerRequest | ActionRegisterInstancesWithLoadBalancerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterInstancesWithLoadBalancerErrorBody]:
        """Adds the specified instances to the specified load balancer. The instance must be a running instance in the
        same network as the load balancer (EC2-Classic or the same VPC). If you have EC2-Classic instances and a load
        balancer in a VPC with ClassicLink enabled, you can link the EC2-Classic instances to that VPC and then register
        the linked EC2-Classic instances with the load balancer in the VPC. Note that RegisterInstanceWithLoadBalancer
        completes when the request has been registered. Instance registration takes a little time to complete. To check
        the state of the registered instances, use DescribeLoadBalancers or DescribeInstanceHealth. After the instance
        is registered, it starts receiving traffic and requests from the load balancer. Any instance that is not in one
        of the Availability Zones registered for the load balancer is moved to the OutOfService state. If an
        Availability Zone is added to the load balancer later, any instances registered with the load balancer move to
        the InService state. To deregister instances from a load balancer, use DeregisterInstancesFromLoadBalancer. For
        more information, see Register or De-Register EC2 Instances in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RegisterInstancesWithLoadBalancer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionRegisterInstancesWithLoadBalancerRequest | ActionRegisterInstancesWithLoadBalancerRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_instances_with_load_balancer_error_mapper,
            request_options=request_options,
        )

    async def set_ip_address_type(
        self,
        body: ActionSetIpAddressTypeRequest | ActionSetIpAddressTypeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetIpAddressTypeErrorBody]:
        """Sets the type of IP addresses used by the subnets of the specified load balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetIpAddressType"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetIpAddressTypeRequest | ActionSetIpAddressTypeRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_ip_address_type_error_mapper,
            request_options=request_options,
        )

    async def set_load_balancer_listener_ssl_certificate(
        self,
        body: (
            ActionSetLoadBalancerListenerSslCertificateRequest | ActionSetLoadBalancerListenerSslCertificateRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetLoadBalancerListenerSslCertificateErrorBody]:
        """Sets the certificate that terminates the specified listener's SSL connections. The specified certificate
        replaces any prior certificate that was used on the same load balancer and port. For more information about
        updating your SSL certificate, see Replace the SSL Certificate for Your Load Balancer in the Classic Load
        Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetLoadBalancerListenerSSLCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionSetLoadBalancerListenerSslCertificateRequest
                        | ActionSetLoadBalancerListenerSslCertificateRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_load_balancer_listener_ssl_certificate_error_mapper,
            request_options=request_options,
        )

    async def set_load_balancer_policies_of_listener(
        self,
        body: ActionSetLoadBalancerPoliciesOfListenerRequest | ActionSetLoadBalancerPoliciesOfListenerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetLoadBalancerPoliciesOfListenerErrorBody]:
        """Replaces the current set of policies for the specified load balancer port with the specified set of policies.
        To enable back-end server authentication, use SetLoadBalancerPoliciesForBackendServer. For more information
        about setting policies, see Update the SSL Negotiation Configuration, Duration-Based Session Stickiness, and
        Application-Controlled Session Stickiness in the Classic Load Balancers Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetLoadBalancerPoliciesOfListener"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionSetLoadBalancerPoliciesOfListenerRequest | ActionSetLoadBalancerPoliciesOfListenerRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_load_balancer_policies_of_listener_error_mapper,
            request_options=request_options,
        )

    async def set_rule_priorities(
        self,
        body: ActionSetRulePrioritiesRequest | ActionSetRulePrioritiesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetRulePrioritiesErrorBody]:
        """Sets the priorities of the specified rules. You can reorder the rules as long as there are no priority
        conflicts in the new order. Any existing rules that you do not specify retain their current priority.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetRulePriorities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetRulePrioritiesRequest | ActionSetRulePrioritiesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_rule_priorities_error_mapper,
            request_options=request_options,
        )

    async def set_security_groups(
        self,
        body: ActionSetSecurityGroupsRequest | ActionSetSecurityGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetSecurityGroupsErrorBody]:
        """Associates the specified security groups with the specified Application Load Balancer or Network Load
        Balancer. The specified security groups override the previously associated security groups. You can't perform
        this operation on a Network Load Balancer unless you specified a security group for the load balancer when you
        created it. You can't associate a security group with a Gateway Load Balancer.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetSecurityGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetSecurityGroupsRequest | ActionSetSecurityGroupsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_security_groups_error_mapper,
            request_options=request_options,
        )

    async def set_subnets(
        self,
        body: ActionSetSubnetsRequest | ActionSetSubnetsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetSubnetsErrorBody]:
        """Enables the Availability Zones for the specified public subnets for the specified Application Load Balancer,
        Network Load Balancer or Gateway Load Balancer. The specified subnets replace the previously enabled subnets.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SetSubnets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionSetSubnetsRequest | ActionSetSubnetsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_subnets_error_mapper,
            request_options=request_options,
        )
