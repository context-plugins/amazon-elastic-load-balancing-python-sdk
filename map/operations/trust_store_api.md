<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrustStoreApi — operations

Accessor: `client.trust_store_api` · Source: `amazon_elastic_load_balancing/apis/trust_store_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.trust_store_api.create_trust_store

- **Route**: `POST /?Action=CreateTrustStore`
- **Auth**: `sigv4`
- **Signature**: `def create_trust_store(body: ActionCreateTrustStoreRequest | ActionCreateTrustStoreRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTrustStoreErrorBody]`
- **Error**: `CreateTrustStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateTrustStoreRequest` | `amazon_elastic_load_balancing/models/action_create_trust_store_request.py` |
| `ActionCreateTrustStoreRequestDict` | `amazon_elastic_load_balancing/models/action_create_trust_store_request.py` |
| `CreateTrustStoreErrorBody` | `amazon_elastic_load_balancing/errors/create_trust_store_error.py` |

### client.trust_store_api.delete_trust_store

- **Route**: `POST /?Action=DeleteTrustStore`
- **Auth**: `sigv4`
- **Signature**: `def delete_trust_store(body: ActionDeleteTrustStoreRequest | ActionDeleteTrustStoreRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTrustStoreErrorBody]`
- **Error**: `DeleteTrustStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteTrustStoreRequest` | `amazon_elastic_load_balancing/models/action_delete_trust_store_request.py` |
| `ActionDeleteTrustStoreRequestDict` | `amazon_elastic_load_balancing/models/action_delete_trust_store_request.py` |
| `DeleteTrustStoreErrorBody` | `amazon_elastic_load_balancing/errors/delete_trust_store_error.py` |

### client.trust_store_api.describe_trust_stores

- **Route**: `POST /?Action=DescribeTrustStores`
- **Auth**: `sigv4`
- **Signature**: `def describe_trust_stores(body: ActionDescribeTrustStoresRequest | ActionDescribeTrustStoresRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTrustStoresErrorBody]`
- **Error**: `DescribeTrustStoresErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTrustStoresRequest` | `amazon_elastic_load_balancing/models/action_describe_trust_stores_request.py` |
| `ActionDescribeTrustStoresRequestDict` | `amazon_elastic_load_balancing/models/action_describe_trust_stores_request.py` |
| `DescribeTrustStoresErrorBody` | `amazon_elastic_load_balancing/errors/describe_trust_stores_error.py` |

### client.trust_store_api.modify_trust_store

- **Route**: `POST /?Action=ModifyTrustStore`
- **Auth**: `sigv4`
- **Signature**: `def modify_trust_store(body: ActionModifyTrustStoreRequest | ActionModifyTrustStoreRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyTrustStoreErrorBody]`
- **Error**: `ModifyTrustStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyTrustStoreRequest` | `amazon_elastic_load_balancing/models/action_modify_trust_store_request.py` |
| `ActionModifyTrustStoreRequestDict` | `amazon_elastic_load_balancing/models/action_modify_trust_store_request.py` |
| `ModifyTrustStoreErrorBody` | `amazon_elastic_load_balancing/errors/modify_trust_store_error.py` |

