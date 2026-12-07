<!-- Generated file — do not edit; regenerated with the SDK. -->

# Targets — operations

Accessor: `client.targets` · Source: `amazon_elastic_load_balancing/apis/targets.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.targets.deregister_targets

- **Route**: `POST /?Action=DeregisterTargets`
- **Auth**: `sigv4`
- **Signature**: `def deregister_targets(body: ActionDeregisterTargetsRequest | ActionDeregisterTargetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterTargetsErrorBody]`
- **Error**: `DeregisterTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeregisterTargetsRequest` | `amazon_elastic_load_balancing/models/action_deregister_targets_request.py` |
| `ActionDeregisterTargetsRequestDict` | `amazon_elastic_load_balancing/models/action_deregister_targets_request.py` |
| `DeregisterTargetsErrorBody` | `amazon_elastic_load_balancing/errors/deregister_targets_error.py` |

### client.targets.describe_target_health2

- **Route**: `POST /?Action=DescribeTargetHealth`
- **Auth**: `sigv4`
- **Signature**: `def describe_target_health2(body: ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTargetHealth2ErrorBody]`
- **Error**: `DescribeTargetHealth2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTargetHealthRequest` | `amazon_elastic_load_balancing/models/action_describe_target_health_request.py` |
| `ActionDescribeTargetHealthRequestDict` | `amazon_elastic_load_balancing/models/action_describe_target_health_request.py` |
| `DescribeTargetHealth2ErrorBody` | `amazon_elastic_load_balancing/errors/describe_target_health2_error.py` |

### client.targets.register_targets

- **Route**: `POST /?Action=RegisterTargets`
- **Auth**: `sigv4`
- **Signature**: `def register_targets(body: ActionRegisterTargetsRequest | ActionRegisterTargetsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterTargetsErrorBody]`
- **Error**: `RegisterTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRegisterTargetsRequest` | `amazon_elastic_load_balancing/models/action_register_targets_request.py` |
| `ActionRegisterTargetsRequestDict` | `amazon_elastic_load_balancing/models/action_register_targets_request.py` |
| `RegisterTargetsErrorBody` | `amazon_elastic_load_balancing/errors/register_targets_error.py` |

