<!-- Generated file — do not edit; regenerated with the SDK. -->

# Rules — operations

Accessor: `client.rules` · Source: `amazon_elastic_load_balancing/apis/rules.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rules.create_rule

- **Route**: `POST /?Action=CreateRule`
- **Auth**: `sigv4`
- **Signature**: `def create_rule(body: ActionCreateRuleRequest | ActionCreateRuleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRuleErrorBody]`
- **Error**: `CreateRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateRuleRequest` | `amazon_elastic_load_balancing/models/action_create_rule_request.py` |
| `ActionCreateRuleRequestDict` | `amazon_elastic_load_balancing/models/action_create_rule_request.py` |
| `CreateRuleErrorBody` | `amazon_elastic_load_balancing/errors/create_rule_error.py` |

### client.rules.delete_rule

- **Route**: `POST /?Action=DeleteRule`
- **Auth**: `sigv4`
- **Signature**: `def delete_rule(body: ActionDeleteRuleRequest | ActionDeleteRuleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRuleErrorBody]`
- **Error**: `DeleteRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteRuleRequest` | `amazon_elastic_load_balancing/models/action_delete_rule_request.py` |
| `ActionDeleteRuleRequestDict` | `amazon_elastic_load_balancing/models/action_delete_rule_request.py` |
| `DeleteRuleErrorBody` | `amazon_elastic_load_balancing/errors/delete_rule_error.py` |

### client.rules.describe_rules

- **Route**: `POST /?Action=DescribeRules`
- **Auth**: `sigv4`
- **Signature**: `def describe_rules(body: ActionDescribeRulesRequest | ActionDescribeRulesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRulesErrorBody]`
- **Error**: `DescribeRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeRulesRequest` | `amazon_elastic_load_balancing/models/action_describe_rules_request.py` |
| `ActionDescribeRulesRequestDict` | `amazon_elastic_load_balancing/models/action_describe_rules_request.py` |
| `DescribeRulesErrorBody` | `amazon_elastic_load_balancing/errors/describe_rules_error.py` |

### client.rules.modify_rule

- **Route**: `POST /?Action=ModifyRule`
- **Auth**: `sigv4`
- **Signature**: `def modify_rule(body: ActionModifyRuleRequest | ActionModifyRuleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyRuleErrorBody]`
- **Error**: `ModifyRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyRuleRequest` | `amazon_elastic_load_balancing/models/action_modify_rule_request.py` |
| `ActionModifyRuleRequestDict` | `amazon_elastic_load_balancing/models/action_modify_rule_request.py` |
| `ModifyRuleErrorBody` | `amazon_elastic_load_balancing/errors/modify_rule_error.py` |

