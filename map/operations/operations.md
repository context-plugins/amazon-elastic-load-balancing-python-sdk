<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_elastic_load_balancing/apis/operations.py` · 35 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.apply_security_groups_to_load_balancer

- **Route**: `POST /?Action=ApplySecurityGroupsToLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def apply_security_groups_to_load_balancer(body: ActionApplySecurityGroupsToLoadBalancerRequest | ActionApplySecurityGroupsToLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ApplySecurityGroupsToLoadBalancerErrorBody]`
- **Error**: `ApplySecurityGroupsToLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionApplySecurityGroupsToLoadBalancerRequest` | `amazon_elastic_load_balancing/models/action_apply_security_groups_to_load_balancer_request.py` |
| `ActionApplySecurityGroupsToLoadBalancerRequestDict` | `amazon_elastic_load_balancing/models/action_apply_security_groups_to_load_balancer_request.py` |
| `ApplySecurityGroupsToLoadBalancerErrorBody` | `amazon_elastic_load_balancing/errors/apply_security_groups_to_load_balancer_error.py` |

### client.operations.configure_health_check

- **Route**: `POST /?Action=ConfigureHealthCheck`
- **Auth**: `sigv4`
- **Signature**: `def configure_health_check(body: ActionConfigureHealthCheckRequest | ActionConfigureHealthCheckRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfigureHealthCheckErrorBody]`
- **Error**: `ConfigureHealthCheckErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionConfigureHealthCheckRequest` | `amazon_elastic_load_balancing/models/action_configure_health_check_request.py` |
| `ActionConfigureHealthCheckRequestDict` | `amazon_elastic_load_balancing/models/action_configure_health_check_request.py` |
| `ConfigureHealthCheckErrorBody` | `amazon_elastic_load_balancing/errors/configure_health_check_error.py` |

### client.operations.create_app_cookie_stickiness_policy

- **Route**: `POST /?Action=CreateAppCookieStickinessPolicy`
- **Auth**: `sigv4`
- **Signature**: `def create_app_cookie_stickiness_policy(body: ActionCreateAppCookieStickinessPolicyRequest | ActionCreateAppCookieStickinessPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAppCookieStickinessPolicyErrorBody]`
- **Error**: `CreateAppCookieStickinessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateAppCookieStickinessPolicyRequest` | `amazon_elastic_load_balancing/models/action_create_app_cookie_stickiness_policy_request.py` |
| `ActionCreateAppCookieStickinessPolicyRequestDict` | `amazon_elastic_load_balancing/models/action_create_app_cookie_stickiness_policy_request.py` |
| `CreateAppCookieStickinessPolicyErrorBody` | `amazon_elastic_load_balancing/errors/create_app_cookie_stickiness_policy_error.py` |

### client.operations.create_lb_cookie_stickiness_policy

- **Route**: `POST /?Action=CreateLBCookieStickinessPolicy`
- **Auth**: `sigv4`
- **Signature**: `def create_lb_cookie_stickiness_policy(body: ActionCreateLbCookieStickinessPolicyRequest | ActionCreateLbCookieStickinessPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLbCookieStickinessPolicyErrorBody]`
- **Error**: `CreateLbCookieStickinessPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateLbCookieStickinessPolicyRequest` | `amazon_elastic_load_balancing/models/action_create_lb_cookie_stickiness_policy_request.py` |
| `ActionCreateLbCookieStickinessPolicyRequestDict` | `amazon_elastic_load_balancing/models/action_create_lb_cookie_stickiness_policy_request.py` |
| `CreateLbCookieStickinessPolicyErrorBody` | `amazon_elastic_load_balancing/errors/create_lb_cookie_stickiness_policy_error.py` |

### client.operations.create_load_balancer_listeners

- **Route**: `POST /?Action=CreateLoadBalancerListeners`
- **Auth**: `sigv4`
- **Signature**: `def create_load_balancer_listeners(body: ActionCreateLoadBalancerListenersRequest | ActionCreateLoadBalancerListenersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLoadBalancerListenersErrorBody]`
- **Error**: `CreateLoadBalancerListenersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateLoadBalancerListenersRequest` | `amazon_elastic_load_balancing/models/action_create_load_balancer_listeners_request.py` |
| `ActionCreateLoadBalancerListenersRequestDict` | `amazon_elastic_load_balancing/models/action_create_load_balancer_listeners_request.py` |
| `CreateLoadBalancerListenersErrorBody` | `amazon_elastic_load_balancing/errors/create_load_balancer_listeners_error.py` |

### client.operations.delete_load_balancer_listeners

- **Route**: `POST /?Action=DeleteLoadBalancerListeners`
- **Auth**: `sigv4`
- **Signature**: `def delete_load_balancer_listeners(body: ActionDeleteLoadBalancerListenersRequest | ActionDeleteLoadBalancerListenersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLoadBalancerListenersErrorBody]`
- **Error**: `DeleteLoadBalancerListenersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteLoadBalancerListenersRequest` | `amazon_elastic_load_balancing/models/action_delete_load_balancer_listeners_request.py` |
| `ActionDeleteLoadBalancerListenersRequestDict` | `amazon_elastic_load_balancing/models/action_delete_load_balancer_listeners_request.py` |
| `DeleteLoadBalancerListenersErrorBody` | `amazon_elastic_load_balancing/errors/delete_load_balancer_listeners_error.py` |

### client.operations.delete_shared_trust_store_association

- **Route**: `POST /?Action=DeleteSharedTrustStoreAssociation`
- **Auth**: `sigv4`
- **Signature**: `def delete_shared_trust_store_association(body: ActionDeleteSharedTrustStoreAssociationRequest | ActionDeleteSharedTrustStoreAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSharedTrustStoreAssociationErrorBody]`
- **Error**: `DeleteSharedTrustStoreAssociationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteSharedTrustStoreAssociationRequest` | `amazon_elastic_load_balancing/models/action_delete_shared_trust_store_association_request.py` |
| `ActionDeleteSharedTrustStoreAssociationRequestDict` | `amazon_elastic_load_balancing/models/action_delete_shared_trust_store_association_request.py` |
| `DeleteSharedTrustStoreAssociationErrorBody` | `amazon_elastic_load_balancing/errors/delete_shared_trust_store_association_error.py` |

### client.operations.deregister_instances_from_load_balancer

- **Route**: `POST /?Action=DeregisterInstancesFromLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def deregister_instances_from_load_balancer(body: ActionDeregisterInstancesFromLoadBalancerRequest | ActionDeregisterInstancesFromLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterInstancesFromLoadBalancerErrorBody]`
- **Error**: `DeregisterInstancesFromLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeregisterInstancesFromLoadBalancerRequest` | `amazon_elastic_load_balancing/models/action_deregister_instances_from_load_balancer_request.py` |
| `ActionDeregisterInstancesFromLoadBalancerRequestDict` | `amazon_elastic_load_balancing/models/action_deregister_instances_from_load_balancer_request.py` |
| `DeregisterInstancesFromLoadBalancerErrorBody` | `amazon_elastic_load_balancing/errors/deregister_instances_from_load_balancer_error.py` |

### client.operations.describe_account_limits

- **Route**: `POST /?Action=DescribeAccountLimits`
- **Auth**: `sigv4`
- **Signature**: `def describe_account_limits(body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAccountLimitsRequest` | `amazon_elastic_load_balancing/models/action_describe_account_limits_request.py` |
| `ActionDescribeAccountLimitsRequestDict` | `amazon_elastic_load_balancing/models/action_describe_account_limits_request.py` |

### client.operations.describe_capacity_reservation

- **Route**: `POST /?Action=DescribeCapacityReservation`
- **Auth**: `sigv4`
- **Signature**: `def describe_capacity_reservation(body: ActionDescribeCapacityReservationRequest | ActionDescribeCapacityReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeCapacityReservationErrorBody]`
- **Error**: `DescribeCapacityReservationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeCapacityReservationRequest` | `amazon_elastic_load_balancing/models/action_describe_capacity_reservation_request.py` |
| `ActionDescribeCapacityReservationRequestDict` | `amazon_elastic_load_balancing/models/action_describe_capacity_reservation_request.py` |
| `DescribeCapacityReservationErrorBody` | `amazon_elastic_load_balancing/errors/describe_capacity_reservation_error.py` |

### client.operations.describe_instance_health

- **Route**: `POST /?Action=DescribeInstanceHealth`
- **Auth**: `sigv4`
- **Signature**: `def describe_instance_health(body: ActionDescribeInstanceHealthRequest | ActionDescribeInstanceHealthRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeInstanceHealthErrorBody]`
- **Error**: `DescribeInstanceHealthErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeInstanceHealthRequest` | `amazon_elastic_load_balancing/models/action_describe_instance_health_request.py` |
| `ActionDescribeInstanceHealthRequestDict` | `amazon_elastic_load_balancing/models/action_describe_instance_health_request.py` |
| `DescribeInstanceHealthErrorBody` | `amazon_elastic_load_balancing/errors/describe_instance_health_error.py` |

### client.operations.describe_listener_attributes

- **Route**: `POST /?Action=DescribeListenerAttributes`
- **Auth**: `sigv4`
- **Signature**: `def describe_listener_attributes(body: ActionDescribeListenerAttributesRequest | ActionDescribeListenerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeListenerAttributesErrorBody]`
- **Error**: `DescribeListenerAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeListenerAttributesRequest` | `amazon_elastic_load_balancing/models/action_describe_listener_attributes_request.py` |
| `ActionDescribeListenerAttributesRequestDict` | `amazon_elastic_load_balancing/models/action_describe_listener_attributes_request.py` |
| `DescribeListenerAttributesErrorBody` | `amazon_elastic_load_balancing/errors/describe_listener_attributes_error.py` |

### client.operations.describe_load_balancer_attributes

- **Route**: `POST /?Action=DescribeLoadBalancerAttributes`
- **Auth**: `sigv4`
- **Signature**: `def describe_load_balancer_attributes(body: ActionDescribeLoadBalancerAttributesRequest | ActionDescribeLoadBalancerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLoadBalancerAttributesErrorBody]`
- **Error**: `DescribeLoadBalancerAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeLoadBalancerAttributesRequest` | `amazon_elastic_load_balancing/models/action_describe_load_balancer_attributes_request.py` |
| `ActionDescribeLoadBalancerAttributesRequestDict` | `amazon_elastic_load_balancing/models/action_describe_load_balancer_attributes_request.py` |
| `DescribeLoadBalancerAttributesErrorBody` | `amazon_elastic_load_balancing/errors/describe_load_balancer_attributes_error.py` |

### client.operations.describe_load_balancer_policy_types

- **Route**: `POST /?Action=DescribeLoadBalancerPolicyTypes`
- **Auth**: `sigv4`
- **Signature**: `def describe_load_balancer_policy_types(body: ActionDescribeLoadBalancerPolicyTypesRequest | ActionDescribeLoadBalancerPolicyTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLoadBalancerPolicyTypesErrorBody]`
- **Error**: `DescribeLoadBalancerPolicyTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeLoadBalancerPolicyTypesRequest` | `amazon_elastic_load_balancing/models/action_describe_load_balancer_policy_types_request.py` |
| `ActionDescribeLoadBalancerPolicyTypesRequestDict` | `amazon_elastic_load_balancing/models/action_describe_load_balancer_policy_types_request.py` |
| `DescribeLoadBalancerPolicyTypesErrorBody` | `amazon_elastic_load_balancing/errors/describe_load_balancer_policy_types_error.py` |

### client.operations.describe_ssl_policies

- **Route**: `POST /?Action=DescribeSSLPolicies`
- **Auth**: `sigv4`
- **Signature**: `def describe_ssl_policies(body: ActionDescribeSslPoliciesRequest | ActionDescribeSslPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeSslPoliciesErrorBody]`
- **Error**: `DescribeSslPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeSslPoliciesRequest` | `amazon_elastic_load_balancing/models/action_describe_ssl_policies_request.py` |
| `ActionDescribeSslPoliciesRequestDict` | `amazon_elastic_load_balancing/models/action_describe_ssl_policies_request.py` |
| `DescribeSslPoliciesErrorBody` | `amazon_elastic_load_balancing/errors/describe_ssl_policies_error.py` |

### client.operations.describe_target_group_attributes

- **Route**: `POST /?Action=DescribeTargetGroupAttributes`
- **Auth**: `sigv4`
- **Signature**: `def describe_target_group_attributes(body: ActionDescribeTargetGroupAttributesRequest | ActionDescribeTargetGroupAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTargetGroupAttributesErrorBody]`
- **Error**: `DescribeTargetGroupAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTargetGroupAttributesRequest` | `amazon_elastic_load_balancing/models/action_describe_target_group_attributes_request.py` |
| `ActionDescribeTargetGroupAttributesRequestDict` | `amazon_elastic_load_balancing/models/action_describe_target_group_attributes_request.py` |
| `DescribeTargetGroupAttributesErrorBody` | `amazon_elastic_load_balancing/errors/describe_target_group_attributes_error.py` |

### client.operations.describe_target_health

- **Route**: `POST /?Action=DescribeTargetHealth`
- **Auth**: `sigv4`
- **Signature**: `def describe_target_health(body: ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTargetHealthErrorBody]`
- **Error**: `DescribeTargetHealthErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTargetHealthRequest` | `amazon_elastic_load_balancing/models/action_describe_target_health_request.py` |
| `ActionDescribeTargetHealthRequestDict` | `amazon_elastic_load_balancing/models/action_describe_target_health_request.py` |
| `DescribeTargetHealthErrorBody` | `amazon_elastic_load_balancing/errors/describe_target_health_error.py` |

### client.operations.describe_trust_store_associations

- **Route**: `POST /?Action=DescribeTrustStoreAssociations`
- **Auth**: `sigv4`
- **Signature**: `def describe_trust_store_associations(body: ActionDescribeTrustStoreAssociationsRequest | ActionDescribeTrustStoreAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTrustStoreAssociationsErrorBody]`
- **Error**: `DescribeTrustStoreAssociationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTrustStoreAssociationsRequest` | `amazon_elastic_load_balancing/models/action_describe_trust_store_associations_request.py` |
| `ActionDescribeTrustStoreAssociationsRequestDict` | `amazon_elastic_load_balancing/models/action_describe_trust_store_associations_request.py` |
| `DescribeTrustStoreAssociationsErrorBody` | `amazon_elastic_load_balancing/errors/describe_trust_store_associations_error.py` |

### client.operations.disable_availability_zones_for_load_balancer

- **Route**: `POST /?Action=DisableAvailabilityZonesForLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def disable_availability_zones_for_load_balancer(body: ActionDisableAvailabilityZonesForLoadBalancerRequest | ActionDisableAvailabilityZonesForLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableAvailabilityZonesForLoadBalancerErrorBody]`
- **Error**: `DisableAvailabilityZonesForLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDisableAvailabilityZonesForLoadBalancerRequest` | `amazon_elastic_load_balancing/models/action_disable_availability_zones_for_load_balancer_request.py` |
| `ActionDisableAvailabilityZonesForLoadBalancerRequestDict` | `amazon_elastic_load_balancing/models/action_disable_availability_zones_for_load_balancer_request.py` |
| `DisableAvailabilityZonesForLoadBalancerErrorBody` | `amazon_elastic_load_balancing/errors/disable_availability_zones_for_load_balancer_error.py` |

### client.operations.enable_availability_zones_for_load_balancer

- **Route**: `POST /?Action=EnableAvailabilityZonesForLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def enable_availability_zones_for_load_balancer(body: ActionEnableAvailabilityZonesForLoadBalancerRequest | ActionEnableAvailabilityZonesForLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableAvailabilityZonesForLoadBalancerErrorBody]`
- **Error**: `EnableAvailabilityZonesForLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionEnableAvailabilityZonesForLoadBalancerRequest` | `amazon_elastic_load_balancing/models/action_enable_availability_zones_for_load_balancer_request.py` |
| `ActionEnableAvailabilityZonesForLoadBalancerRequestDict` | `amazon_elastic_load_balancing/models/action_enable_availability_zones_for_load_balancer_request.py` |
| `EnableAvailabilityZonesForLoadBalancerErrorBody` | `amazon_elastic_load_balancing/errors/enable_availability_zones_for_load_balancer_error.py` |

### client.operations.get_resource_policy

- **Route**: `POST /?Action=GetResourcePolicy`
- **Auth**: `sigv4`
- **Signature**: `def get_resource_policy(body: ActionGetResourcePolicyRequest | ActionGetResourcePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetResourcePolicyErrorBody]`
- **Error**: `GetResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetResourcePolicyRequest` | `amazon_elastic_load_balancing/models/action_get_resource_policy_request.py` |
| `ActionGetResourcePolicyRequestDict` | `amazon_elastic_load_balancing/models/action_get_resource_policy_request.py` |
| `GetResourcePolicyErrorBody` | `amazon_elastic_load_balancing/errors/get_resource_policy_error.py` |

### client.operations.get_trust_store_ca_certificates_bundle

- **Route**: `POST /?Action=GetTrustStoreCaCertificatesBundle`
- **Auth**: `sigv4`
- **Signature**: `def get_trust_store_ca_certificates_bundle(body: ActionGetTrustStoreCaCertificatesBundleRequest | ActionGetTrustStoreCaCertificatesBundleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTrustStoreCaCertificatesBundleErrorBody]`
- **Error**: `GetTrustStoreCaCertificatesBundleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetTrustStoreCaCertificatesBundleRequest` | `amazon_elastic_load_balancing/models/action_get_trust_store_ca_certificates_bundle_request.py` |
| `ActionGetTrustStoreCaCertificatesBundleRequestDict` | `amazon_elastic_load_balancing/models/action_get_trust_store_ca_certificates_bundle_request.py` |
| `GetTrustStoreCaCertificatesBundleErrorBody` | `amazon_elastic_load_balancing/errors/get_trust_store_ca_certificates_bundle_error.py` |

### client.operations.get_trust_store_revocation_content

- **Route**: `POST /?Action=GetTrustStoreRevocationContent`
- **Auth**: `sigv4`
- **Signature**: `def get_trust_store_revocation_content(body: ActionGetTrustStoreRevocationContentRequest | ActionGetTrustStoreRevocationContentRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTrustStoreRevocationContentErrorBody]`
- **Error**: `GetTrustStoreRevocationContentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetTrustStoreRevocationContentRequest` | `amazon_elastic_load_balancing/models/action_get_trust_store_revocation_content_request.py` |
| `ActionGetTrustStoreRevocationContentRequestDict` | `amazon_elastic_load_balancing/models/action_get_trust_store_revocation_content_request.py` |
| `GetTrustStoreRevocationContentErrorBody` | `amazon_elastic_load_balancing/errors/get_trust_store_revocation_content_error.py` |

### client.operations.modify_capacity_reservation

- **Route**: `POST /?Action=ModifyCapacityReservation`
- **Auth**: `sigv4`
- **Signature**: `def modify_capacity_reservation(body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyCapacityReservationErrorBody]`
- **Error**: `ModifyCapacityReservationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyCapacityReservationRequest` | `amazon_elastic_load_balancing/models/action_modify_capacity_reservation_request.py` |
| `ActionModifyCapacityReservationRequestDict` | `amazon_elastic_load_balancing/models/action_modify_capacity_reservation_request.py` |
| `ModifyCapacityReservationErrorBody` | `amazon_elastic_load_balancing/errors/modify_capacity_reservation_error.py` |

### client.operations.modify_ip_pools

- **Route**: `POST /?Action=ModifyIpPools`
- **Auth**: `sigv4`
- **Signature**: `def modify_ip_pools(body: ActionModifyIpPoolsRequest | ActionModifyIpPoolsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyIpPoolsErrorBody]`
- **Error**: `ModifyIpPoolsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyIpPoolsRequest` | `amazon_elastic_load_balancing/models/action_modify_ip_pools_request.py` |
| `ActionModifyIpPoolsRequestDict` | `amazon_elastic_load_balancing/models/action_modify_ip_pools_request.py` |
| `ModifyIpPoolsErrorBody` | `amazon_elastic_load_balancing/errors/modify_ip_pools_error.py` |

### client.operations.modify_listener_attributes

- **Route**: `POST /?Action=ModifyListenerAttributes`
- **Auth**: `sigv4`
- **Signature**: `def modify_listener_attributes(body: ActionModifyListenerAttributesRequest | ActionModifyListenerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyListenerAttributesErrorBody]`
- **Error**: `ModifyListenerAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyListenerAttributesRequest` | `amazon_elastic_load_balancing/models/action_modify_listener_attributes_request.py` |
| `ActionModifyListenerAttributesRequestDict` | `amazon_elastic_load_balancing/models/action_modify_listener_attributes_request.py` |
| `ModifyListenerAttributesErrorBody` | `amazon_elastic_load_balancing/errors/modify_listener_attributes_error.py` |

### client.operations.modify_load_balancer_attributes2

- **Route**: `POST /?Action=ModifyLoadBalancerAttributes`
- **Auth**: `sigv4`
- **Signature**: `def modify_load_balancer_attributes2(body: ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyLoadBalancerAttributes2ErrorBody]`
- **Error**: `ModifyLoadBalancerAttributes2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyLoadBalancerAttributesRequest` | `amazon_elastic_load_balancing/models/action_modify_load_balancer_attributes_request.py` |
| `ActionModifyLoadBalancerAttributesRequestDict` | `amazon_elastic_load_balancing/models/action_modify_load_balancer_attributes_request.py` |
| `ModifyLoadBalancerAttributes2ErrorBody` | `amazon_elastic_load_balancing/errors/modify_load_balancer_attributes2_error.py` |

### client.operations.modify_target_group_attributes

- **Route**: `POST /?Action=ModifyTargetGroupAttributes`
- **Auth**: `sigv4`
- **Signature**: `def modify_target_group_attributes(body: ActionModifyTargetGroupAttributesRequest | ActionModifyTargetGroupAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyTargetGroupAttributesErrorBody]`
- **Error**: `ModifyTargetGroupAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyTargetGroupAttributesRequest` | `amazon_elastic_load_balancing/models/action_modify_target_group_attributes_request.py` |
| `ActionModifyTargetGroupAttributesRequestDict` | `amazon_elastic_load_balancing/models/action_modify_target_group_attributes_request.py` |
| `ModifyTargetGroupAttributesErrorBody` | `amazon_elastic_load_balancing/errors/modify_target_group_attributes_error.py` |

### client.operations.register_instances_with_load_balancer

- **Route**: `POST /?Action=RegisterInstancesWithLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def register_instances_with_load_balancer(body: ActionRegisterInstancesWithLoadBalancerRequest | ActionRegisterInstancesWithLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterInstancesWithLoadBalancerErrorBody]`
- **Error**: `RegisterInstancesWithLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRegisterInstancesWithLoadBalancerRequest` | `amazon_elastic_load_balancing/models/action_register_instances_with_load_balancer_request.py` |
| `ActionRegisterInstancesWithLoadBalancerRequestDict` | `amazon_elastic_load_balancing/models/action_register_instances_with_load_balancer_request.py` |
| `RegisterInstancesWithLoadBalancerErrorBody` | `amazon_elastic_load_balancing/errors/register_instances_with_load_balancer_error.py` |

### client.operations.set_ip_address_type

- **Route**: `POST /?Action=SetIpAddressType`
- **Auth**: `sigv4`
- **Signature**: `def set_ip_address_type(body: ActionSetIpAddressTypeRequest | ActionSetIpAddressTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetIpAddressTypeErrorBody]`
- **Error**: `SetIpAddressTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetIpAddressTypeRequest` | `amazon_elastic_load_balancing/models/action_set_ip_address_type_request.py` |
| `ActionSetIpAddressTypeRequestDict` | `amazon_elastic_load_balancing/models/action_set_ip_address_type_request.py` |
| `SetIpAddressTypeErrorBody` | `amazon_elastic_load_balancing/errors/set_ip_address_type_error.py` |

### client.operations.set_load_balancer_listener_ssl_certificate

- **Route**: `POST /?Action=SetLoadBalancerListenerSSLCertificate`
- **Auth**: `sigv4`
- **Signature**: `def set_load_balancer_listener_ssl_certificate(body: ActionSetLoadBalancerListenerSslCertificateRequest | ActionSetLoadBalancerListenerSslCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetLoadBalancerListenerSslCertificateErrorBody]`
- **Error**: `SetLoadBalancerListenerSslCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetLoadBalancerListenerSslCertificateRequest` | `amazon_elastic_load_balancing/models/action_set_load_balancer_listener_ssl_certificate_request.py` |
| `ActionSetLoadBalancerListenerSslCertificateRequestDict` | `amazon_elastic_load_balancing/models/action_set_load_balancer_listener_ssl_certificate_request.py` |
| `SetLoadBalancerListenerSslCertificateErrorBody` | `amazon_elastic_load_balancing/errors/set_load_balancer_listener_ssl_certificate_error.py` |

### client.operations.set_load_balancer_policies_of_listener

- **Route**: `POST /?Action=SetLoadBalancerPoliciesOfListener`
- **Auth**: `sigv4`
- **Signature**: `def set_load_balancer_policies_of_listener(body: ActionSetLoadBalancerPoliciesOfListenerRequest | ActionSetLoadBalancerPoliciesOfListenerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetLoadBalancerPoliciesOfListenerErrorBody]`
- **Error**: `SetLoadBalancerPoliciesOfListenerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetLoadBalancerPoliciesOfListenerRequest` | `amazon_elastic_load_balancing/models/action_set_load_balancer_policies_of_listener_request.py` |
| `ActionSetLoadBalancerPoliciesOfListenerRequestDict` | `amazon_elastic_load_balancing/models/action_set_load_balancer_policies_of_listener_request.py` |
| `SetLoadBalancerPoliciesOfListenerErrorBody` | `amazon_elastic_load_balancing/errors/set_load_balancer_policies_of_listener_error.py` |

### client.operations.set_rule_priorities

- **Route**: `POST /?Action=SetRulePriorities`
- **Auth**: `sigv4`
- **Signature**: `def set_rule_priorities(body: ActionSetRulePrioritiesRequest | ActionSetRulePrioritiesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetRulePrioritiesErrorBody]`
- **Error**: `SetRulePrioritiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetRulePrioritiesRequest` | `amazon_elastic_load_balancing/models/action_set_rule_priorities_request.py` |
| `ActionSetRulePrioritiesRequestDict` | `amazon_elastic_load_balancing/models/action_set_rule_priorities_request.py` |
| `SetRulePrioritiesErrorBody` | `amazon_elastic_load_balancing/errors/set_rule_priorities_error.py` |

### client.operations.set_security_groups

- **Route**: `POST /?Action=SetSecurityGroups`
- **Auth**: `sigv4`
- **Signature**: `def set_security_groups(body: ActionSetSecurityGroupsRequest | ActionSetSecurityGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetSecurityGroupsErrorBody]`
- **Error**: `SetSecurityGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetSecurityGroupsRequest` | `amazon_elastic_load_balancing/models/action_set_security_groups_request.py` |
| `ActionSetSecurityGroupsRequestDict` | `amazon_elastic_load_balancing/models/action_set_security_groups_request.py` |
| `SetSecurityGroupsErrorBody` | `amazon_elastic_load_balancing/errors/set_security_groups_error.py` |

### client.operations.set_subnets

- **Route**: `POST /?Action=SetSubnets`
- **Auth**: `sigv4`
- **Signature**: `def set_subnets(body: ActionSetSubnetsRequest | ActionSetSubnetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetSubnetsErrorBody]`
- **Error**: `SetSubnetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetSubnetsRequest` | `amazon_elastic_load_balancing/models/action_set_subnets_request.py` |
| `ActionSetSubnetsRequestDict` | `amazon_elastic_load_balancing/models/action_set_subnets_request.py` |
| `SetSubnetsErrorBody` | `amazon_elastic_load_balancing/errors/set_subnets_error.py` |

