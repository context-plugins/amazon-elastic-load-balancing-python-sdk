<!-- Generated file — do not edit; regenerated with the SDK. -->

# Listeners — operations

Accessor: `client.listeners` · Source: `amazon_elastic_load_balancing/apis/listeners.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.listeners.create_listener

- **Route**: `POST /?Action=CreateListener`
- **Auth**: `sigv4`
- **Signature**: `def create_listener(body: ActionCreateListenerRequest | ActionCreateListenerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateListenerErrorBody]`
- **Error**: `CreateListenerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateListenerRequest` | `amazon_elastic_load_balancing/models/action_create_listener_request.py` |
| `ActionCreateListenerRequestDict` | `amazon_elastic_load_balancing/models/action_create_listener_request.py` |
| `CreateListenerErrorBody` | `amazon_elastic_load_balancing/errors/create_listener_error.py` |

### client.listeners.delete_listener

- **Route**: `POST /?Action=DeleteListener`
- **Auth**: `sigv4`
- **Signature**: `def delete_listener(body: ActionDeleteListenerRequest | ActionDeleteListenerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteListenerErrorBody]`
- **Error**: `DeleteListenerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteListenerRequest` | `amazon_elastic_load_balancing/models/action_delete_listener_request.py` |
| `ActionDeleteListenerRequestDict` | `amazon_elastic_load_balancing/models/action_delete_listener_request.py` |
| `DeleteListenerErrorBody` | `amazon_elastic_load_balancing/errors/delete_listener_error.py` |

### client.listeners.describe_listeners

- **Route**: `POST /?Action=DescribeListeners`
- **Auth**: `sigv4`
- **Signature**: `def describe_listeners(body: ActionDescribeListenersRequest | ActionDescribeListenersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeListenersErrorBody]`
- **Error**: `DescribeListenersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeListenersRequest` | `amazon_elastic_load_balancing/models/action_describe_listeners_request.py` |
| `ActionDescribeListenersRequestDict` | `amazon_elastic_load_balancing/models/action_describe_listeners_request.py` |
| `DescribeListenersErrorBody` | `amazon_elastic_load_balancing/errors/describe_listeners_error.py` |

### client.listeners.modify_listener

- **Route**: `POST /?Action=ModifyListener`
- **Auth**: `sigv4`
- **Signature**: `def modify_listener(body: ActionModifyListenerRequest | ActionModifyListenerRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyListenerErrorBody]`
- **Error**: `ModifyListenerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyListenerRequest` | `amazon_elastic_load_balancing/models/action_modify_listener_request.py` |
| `ActionModifyListenerRequestDict` | `amazon_elastic_load_balancing/models/action_modify_listener_request.py` |
| `ModifyListenerErrorBody` | `amazon_elastic_load_balancing/errors/modify_listener_error.py` |

