<!-- Generated file — do not edit; regenerated with the SDK. -->

# TargetGroups — operations

Accessor: `client.target_groups` · Source: `amazon_elastic_load_balancing/apis/target_groups.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.target_groups.create_target_group

- **Route**: `POST /?Action=CreateTargetGroup`
- **Auth**: `sigv4`
- **Signature**: `def create_target_group(body: ActionCreateTargetGroupRequest | ActionCreateTargetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTargetGroupErrorBody]`
- **Error**: `CreateTargetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateTargetGroupRequest` | `amazon_elastic_load_balancing/models/action_create_target_group_request.py` |
| `ActionCreateTargetGroupRequestDict` | `amazon_elastic_load_balancing/models/action_create_target_group_request.py` |
| `CreateTargetGroupErrorBody` | `amazon_elastic_load_balancing/errors/create_target_group_error.py` |

### client.target_groups.delete_target_group

- **Route**: `POST /?Action=DeleteTargetGroup`
- **Auth**: `sigv4`
- **Signature**: `def delete_target_group(body: ActionDeleteTargetGroupRequest | ActionDeleteTargetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTargetGroupErrorBody]`
- **Error**: `DeleteTargetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteTargetGroupRequest` | `amazon_elastic_load_balancing/models/action_delete_target_group_request.py` |
| `ActionDeleteTargetGroupRequestDict` | `amazon_elastic_load_balancing/models/action_delete_target_group_request.py` |
| `DeleteTargetGroupErrorBody` | `amazon_elastic_load_balancing/errors/delete_target_group_error.py` |

### client.target_groups.describe_target_groups

- **Route**: `POST /?Action=DescribeTargetGroups`
- **Auth**: `sigv4`
- **Signature**: `def describe_target_groups(body: ActionDescribeTargetGroupsRequest | ActionDescribeTargetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTargetGroupsErrorBody]`
- **Error**: `DescribeTargetGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTargetGroupsRequest` | `amazon_elastic_load_balancing/models/action_describe_target_groups_request.py` |
| `ActionDescribeTargetGroupsRequestDict` | `amazon_elastic_load_balancing/models/action_describe_target_groups_request.py` |
| `DescribeTargetGroupsErrorBody` | `amazon_elastic_load_balancing/errors/describe_target_groups_error.py` |

### client.target_groups.modify_target_group

- **Route**: `POST /?Action=ModifyTargetGroup`
- **Auth**: `sigv4`
- **Signature**: `def modify_target_group(body: ActionModifyTargetGroupRequest | ActionModifyTargetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyTargetGroupErrorBody]`
- **Error**: `ModifyTargetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyTargetGroupRequest` | `amazon_elastic_load_balancing/models/action_modify_target_group_request.py` |
| `ActionModifyTargetGroupRequestDict` | `amazon_elastic_load_balancing/models/action_modify_target_group_request.py` |
| `ModifyTargetGroupErrorBody` | `amazon_elastic_load_balancing/errors/modify_target_group_error.py` |

