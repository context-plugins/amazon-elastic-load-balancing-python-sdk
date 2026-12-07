<!-- Generated file — do not edit; regenerated with the SDK. -->

# LoadBalancerPolicy — operations

Accessor: `client.load_balancer_policy` · Source: `amazon_elastic_load_balancing/apis/load_balancer_policy.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.load_balancer_policy.create_load_balancer_policy

- **Route**: `POST /?Action=CreateLoadBalancerPolicy`
- **Auth**: `sigv4`
- **Signature**: `def create_load_balancer_policy(body: ActionCreateLoadBalancerPolicyRequest | ActionCreateLoadBalancerPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLoadBalancerPolicyErrorBody]`
- **Error**: `CreateLoadBalancerPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateLoadBalancerPolicyRequest` | `amazon_elastic_load_balancing/models/action_create_load_balancer_policy_request.py` |
| `ActionCreateLoadBalancerPolicyRequestDict` | `amazon_elastic_load_balancing/models/action_create_load_balancer_policy_request.py` |
| `CreateLoadBalancerPolicyErrorBody` | `amazon_elastic_load_balancing/errors/create_load_balancer_policy_error.py` |

### client.load_balancer_policy.delete_load_balancer_policy

- **Route**: `POST /?Action=DeleteLoadBalancerPolicy`
- **Auth**: `sigv4`
- **Signature**: `def delete_load_balancer_policy(body: ActionDeleteLoadBalancerPolicyRequest | ActionDeleteLoadBalancerPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLoadBalancerPolicyErrorBody]`
- **Error**: `DeleteLoadBalancerPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteLoadBalancerPolicyRequest` | `amazon_elastic_load_balancing/models/action_delete_load_balancer_policy_request.py` |
| `ActionDeleteLoadBalancerPolicyRequestDict` | `amazon_elastic_load_balancing/models/action_delete_load_balancer_policy_request.py` |
| `DeleteLoadBalancerPolicyErrorBody` | `amazon_elastic_load_balancing/errors/delete_load_balancer_policy_error.py` |

### client.load_balancer_policy.describe_load_balancer_policies

- **Route**: `POST /?Action=DescribeLoadBalancerPolicies`
- **Auth**: `sigv4`
- **Signature**: `def describe_load_balancer_policies(body: ActionDescribeLoadBalancerPoliciesRequest | ActionDescribeLoadBalancerPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLoadBalancerPoliciesErrorBody]`
- **Error**: `DescribeLoadBalancerPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeLoadBalancerPoliciesRequest` | `amazon_elastic_load_balancing/models/action_describe_load_balancer_policies_request.py` |
| `ActionDescribeLoadBalancerPoliciesRequestDict` | `amazon_elastic_load_balancing/models/action_describe_load_balancer_policies_request.py` |
| `DescribeLoadBalancerPoliciesErrorBody` | `amazon_elastic_load_balancing/errors/describe_load_balancer_policies_error.py` |

### client.load_balancer_policy.set_load_balancer_policies_for_backend_server

- **Route**: `POST /?Action=SetLoadBalancerPoliciesForBackendServer`
- **Auth**: `sigv4`
- **Signature**: `def set_load_balancer_policies_for_backend_server(body: ActionSetLoadBalancerPoliciesForBackendServerRequest | ActionSetLoadBalancerPoliciesForBackendServerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetLoadBalancerPoliciesForBackendServerErrorBody]`
- **Error**: `SetLoadBalancerPoliciesForBackendServerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetLoadBalancerPoliciesForBackendServerRequest` | `amazon_elastic_load_balancing/models/action_set_load_balancer_policies_for_backend_server_request.py` |
| `ActionSetLoadBalancerPoliciesForBackendServerRequestDict` | `amazon_elastic_load_balancing/models/action_set_load_balancer_policies_for_backend_server_request.py` |
| `SetLoadBalancerPoliciesForBackendServerErrorBody` | `amazon_elastic_load_balancing/errors/set_load_balancer_policies_for_backend_server_error.py` |

