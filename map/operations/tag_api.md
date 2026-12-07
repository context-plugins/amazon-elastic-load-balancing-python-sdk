<!-- Generated file — do not edit; regenerated with the SDK. -->

# TagApi — operations

Accessor: `client.tag_api` · Source: `amazon_elastic_load_balancing/apis/tag_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tag_api.add_tags

- **Route**: `POST /?Action=AddTags`
- **Auth**: `sigv4`
- **Signature**: `def add_tags(body: ActionAddTagsRequest | ActionAddTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsErrorBody]`
- **Error**: `AddTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddTagsRequest` | `amazon_elastic_load_balancing/models/action_add_tags_request.py` |
| `ActionAddTagsRequestDict` | `amazon_elastic_load_balancing/models/action_add_tags_request.py` |
| `AddTagsErrorBody` | `amazon_elastic_load_balancing/errors/add_tags_error.py` |

### client.tag_api.describe_tags

- **Route**: `POST /?Action=DescribeTags`
- **Auth**: `sigv4`
- **Signature**: `def describe_tags(body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTagsErrorBody]`
- **Error**: `DescribeTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeTagsRequest` | `amazon_elastic_load_balancing/models/action_describe_tags_request.py` |
| `ActionDescribeTagsRequestDict` | `amazon_elastic_load_balancing/models/action_describe_tags_request.py` |
| `DescribeTagsErrorBody` | `amazon_elastic_load_balancing/errors/describe_tags_error.py` |

### client.tag_api.remove_tags

- **Route**: `POST /?Action=RemoveTags`
- **Auth**: `sigv4`
- **Signature**: `def remove_tags(body: ActionRemoveTagsRequest | ActionRemoveTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsErrorBody]`
- **Error**: `RemoveTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveTagsRequest` | `amazon_elastic_load_balancing/models/action_remove_tags_request.py` |
| `ActionRemoveTagsRequestDict` | `amazon_elastic_load_balancing/models/action_remove_tags_request.py` |
| `RemoveTagsErrorBody` | `amazon_elastic_load_balancing/errors/remove_tags_error.py` |

