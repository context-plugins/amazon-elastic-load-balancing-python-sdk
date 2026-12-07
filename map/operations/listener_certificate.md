<!-- Generated file — do not edit; regenerated with the SDK. -->

# ListenerCertificate — operations

Accessor: `client.listener_certificate` · Source: `amazon_elastic_load_balancing/apis/listener_certificate.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.listener_certificate.add_listener_certificates

- **Route**: `POST /?Action=AddListenerCertificates`
- **Auth**: `sigv4`
- **Signature**: `def add_listener_certificates(body: ActionAddListenerCertificatesRequest | ActionAddListenerCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddListenerCertificatesErrorBody]`
- **Error**: `AddListenerCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddListenerCertificatesRequest` | `amazon_elastic_load_balancing/models/action_add_listener_certificates_request.py` |
| `ActionAddListenerCertificatesRequestDict` | `amazon_elastic_load_balancing/models/action_add_listener_certificates_request.py` |
| `AddListenerCertificatesErrorBody` | `amazon_elastic_load_balancing/errors/add_listener_certificates_error.py` |

### client.listener_certificate.describe_listener_certificates

- **Route**: `POST /?Action=DescribeListenerCertificates`
- **Auth**: `sigv4`
- **Signature**: `def describe_listener_certificates(body: ActionDescribeListenerCertificatesRequest | ActionDescribeListenerCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeListenerCertificatesErrorBody]`
- **Error**: `DescribeListenerCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeListenerCertificatesRequest` | `amazon_elastic_load_balancing/models/action_describe_listener_certificates_request.py` |
| `ActionDescribeListenerCertificatesRequestDict` | `amazon_elastic_load_balancing/models/action_describe_listener_certificates_request.py` |
| `DescribeListenerCertificatesErrorBody` | `amazon_elastic_load_balancing/errors/describe_listener_certificates_error.py` |

### client.listener_certificate.remove_listener_certificates

- **Route**: `POST /?Action=RemoveListenerCertificates`
- **Auth**: `sigv4`
- **Signature**: `def remove_listener_certificates(body: ActionRemoveListenerCertificatesRequest | ActionRemoveListenerCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveListenerCertificatesErrorBody]`
- **Error**: `RemoveListenerCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveListenerCertificatesRequest` | `amazon_elastic_load_balancing/models/action_remove_listener_certificates_request.py` |
| `ActionRemoveListenerCertificatesRequestDict` | `amazon_elastic_load_balancing/models/action_remove_listener_certificates_request.py` |
| `RemoveListenerCertificatesErrorBody` | `amazon_elastic_load_balancing/errors/remove_listener_certificates_error.py` |

