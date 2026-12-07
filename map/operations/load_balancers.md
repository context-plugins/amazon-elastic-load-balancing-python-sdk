<!-- Generated file — do not edit; regenerated with the SDK. -->

# LoadBalancers — operations

Accessor: `client.load_balancers` · Source: `amazon_elastic_load_balancing/apis/load_balancers.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.load_balancers.attach_load_balancer_to_subnets

- **Route**: `POST /?Action=AttachLoadBalancerToSubnets`
- **Auth**: `sigv4`
- **Signature**: `def attach_load_balancer_to_subnets(body: ActionAttachLoadBalancerToSubnetsRequest | ActionAttachLoadBalancerToSubnetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachLoadBalancerToSubnetsErrorBody]`
- **Error**: `AttachLoadBalancerToSubnetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAttachLoadBalancerToSubnetsRequest` | `amazon_elastic_load_balancing/models/action_attach_load_balancer_to_subnets_request.py` |
| `ActionAttachLoadBalancerToSubnetsRequestDict` | `amazon_elastic_load_balancing/models/action_attach_load_balancer_to_subnets_request.py` |
| `AttachLoadBalancerToSubnetsErrorBody` | `amazon_elastic_load_balancing/errors/attach_load_balancer_to_subnets_error.py` |

### client.load_balancers.create_load_balancer

- **Route**: `POST /?Action=CreateLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def create_load_balancer(body: ActionCreateLoadBalancerRequest | ActionCreateLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLoadBalancerErrorBody]`
- **Error**: `CreateLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateLoadBalancerRequest` | `amazon_elastic_load_balancing/models/action_create_load_balancer_request.py` |
| `ActionCreateLoadBalancerRequestDict` | `amazon_elastic_load_balancing/models/action_create_load_balancer_request.py` |
| `CreateLoadBalancerErrorBody` | `amazon_elastic_load_balancing/errors/create_load_balancer_error.py` |

### client.load_balancers.delete_load_balancer

- **Route**: `POST /?Action=DeleteLoadBalancer`
- **Auth**: `sigv4`
- **Signature**: `def delete_load_balancer(body: ActionDeleteLoadBalancerRequest | ActionDeleteLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLoadBalancerErrorBody]`
- **Error**: `DeleteLoadBalancerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteLoadBalancerRequest` | `amazon_elastic_load_balancing/models/action_delete_load_balancer_request.py` |
| `ActionDeleteLoadBalancerRequestDict` | `amazon_elastic_load_balancing/models/action_delete_load_balancer_request.py` |
| `DeleteLoadBalancerErrorBody` | `amazon_elastic_load_balancing/errors/delete_load_balancer_error.py` |

### client.load_balancers.describe_load_balancers

- **Route**: `POST /?Action=DescribeLoadBalancers`
- **Auth**: `sigv4`
- **Signature**: `def describe_load_balancers(body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeLoadBalancersErrorBody]`
- **Error**: `DescribeLoadBalancersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeLoadBalancersRequest` | `amazon_elastic_load_balancing/models/action_describe_load_balancers_request.py` |
| `ActionDescribeLoadBalancersRequestDict` | `amazon_elastic_load_balancing/models/action_describe_load_balancers_request.py` |
| `DescribeLoadBalancersErrorBody` | `amazon_elastic_load_balancing/errors/describe_load_balancers_error.py` |

### client.load_balancers.detach_load_balancer_from_subnets

- **Route**: `POST /?Action=DetachLoadBalancerFromSubnets`
- **Auth**: `sigv4`
- **Signature**: `def detach_load_balancer_from_subnets(body: ActionDetachLoadBalancerFromSubnetsRequest | ActionDetachLoadBalancerFromSubnetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachLoadBalancerFromSubnetsErrorBody]`
- **Error**: `DetachLoadBalancerFromSubnetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetachLoadBalancerFromSubnetsRequest` | `amazon_elastic_load_balancing/models/action_detach_load_balancer_from_subnets_request.py` |
| `ActionDetachLoadBalancerFromSubnetsRequestDict` | `amazon_elastic_load_balancing/models/action_detach_load_balancer_from_subnets_request.py` |
| `DetachLoadBalancerFromSubnetsErrorBody` | `amazon_elastic_load_balancing/errors/detach_load_balancer_from_subnets_error.py` |

### client.load_balancers.modify_load_balancer_attributes

- **Route**: `POST /?Action=ModifyLoadBalancerAttributes`
- **Auth**: `sigv4`
- **Signature**: `def modify_load_balancer_attributes(body: ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyLoadBalancerAttributesErrorBody]`
- **Error**: `ModifyLoadBalancerAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyLoadBalancerAttributesRequest` | `amazon_elastic_load_balancing/models/action_modify_load_balancer_attributes_request.py` |
| `ActionModifyLoadBalancerAttributesRequestDict` | `amazon_elastic_load_balancing/models/action_modify_load_balancer_attributes_request.py` |
| `ModifyLoadBalancerAttributesErrorBody` | `amazon_elastic_load_balancing/errors/modify_load_balancer_attributes_error.py` |

