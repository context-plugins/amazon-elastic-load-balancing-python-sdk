<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrustStoreRevocationApi — operations

Accessor: `client.trust_store_revocation_api` · Source: `amazon_elastic_load_balancing/apis/trust_store_revocation_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.trust_store_revocation_api.add_trust_store_revocations

- **Route**: `POST /?Action=AddTrustStoreRevocations`
- **Auth**: `sigv4`
- **Signature**: `def add_trust_store_revocations(body: ActionAddTrustStoreRevocationsRequest | ActionAddTrustStoreRevocationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTrustStoreRevocationsErrorBody]`
- **Error**: `AddTrustStoreRevocationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddTrustStoreRevocationsRequest` | `amazon_elastic_load_balancing/models/action_add_trust_store_revocations_request.py` |
| `ActionAddTrustStoreRevocationsRequestDict` | `amazon_elastic_load_balancing/models/action_add_trust_store_revocations_request.py` |
| `AddTrustStoreRevocationsErrorBody` | `amazon_elastic_load_balancing/errors/add_trust_store_revocations_error.py` |

### client.trust_store_revocation_api.describe_trust_store_revocations

- **Route**: `POST /?Action=DescribeTrustStoreRevocations`
- **Auth**: `sigv4`
- **Signature**: `def describe_trust_store_revocations(body: ActionDescribeTrustStoreRevocationsRequest | ActionDescribeTrustStoreRevocationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTrustStoreRevocationsErrorBody]`
- **Error**: `DescribeTrustStoreRevocationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTrustStoreRevocationsRequest` | `amazon_elastic_load_balancing/models/action_describe_trust_store_revocations_request.py` |
| `ActionDescribeTrustStoreRevocationsRequestDict` | `amazon_elastic_load_balancing/models/action_describe_trust_store_revocations_request.py` |
| `DescribeTrustStoreRevocationsErrorBody` | `amazon_elastic_load_balancing/errors/describe_trust_store_revocations_error.py` |

### client.trust_store_revocation_api.remove_trust_store_revocations

- **Route**: `POST /?Action=RemoveTrustStoreRevocations`
- **Auth**: `sigv4`
- **Signature**: `def remove_trust_store_revocations(body: ActionRemoveTrustStoreRevocationsRequest | ActionRemoveTrustStoreRevocationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTrustStoreRevocationsErrorBody]`
- **Error**: `RemoveTrustStoreRevocationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveTrustStoreRevocationsRequest` | `amazon_elastic_load_balancing/models/action_remove_trust_store_revocations_request.py` |
| `ActionRemoveTrustStoreRevocationsRequestDict` | `amazon_elastic_load_balancing/models/action_remove_trust_store_revocations_request.py` |
| `RemoveTrustStoreRevocationsErrorBody` | `amazon_elastic_load_balancing/errors/remove_trust_store_revocations_error.py` |

