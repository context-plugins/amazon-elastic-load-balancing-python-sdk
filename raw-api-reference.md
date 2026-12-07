# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonElasticLoadBalancingClient](amazon_elastic_load_balancing/client.py)

## ListenerCertificate

> Source: [ListenerCertificate](amazon_elastic_load_balancing/apis/listener_certificate.py)

<details>
<summary><code>def add_listener_certificates(body: ActionAddListenerCertificatesRequest | ActionAddListenerCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddListenerCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified SSL server certificate to the certificate list for the specified HTTPS or TLS listener. If the certificate in already in the certificate list, the call is successful but the certificate is not added again. For more information, see SSL certificates in the Application Load Balancers Guide or Server certificates in the Network Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listener_certificate.with_raw_response.add_listener_certificates(
    ActionAddListenerCertificatesRequest(listener_arn="some example string", certificates=[Certificate()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddListenerCertificatesErrorBody
```

**Async**

```python
result = await async_client.listener_certificate.with_raw_response.add_listener_certificates(
    ActionAddListenerCertificatesRequest(listener_arn="some example string", certificates=[Certificate()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddListenerCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddListenerCertificatesRequest](amazon_elastic_load_balancing/models/action_add_listener_certificates_request.py) \| [ActionAddListenerCertificatesRequestDict](amazon_elastic_load_balancing/models/action_add_listener_certificates_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [AddListenerCertificatesErrorBody](amazon_elastic_load_balancing/errors/add_listener_certificates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddListenerCertificatesErrorBody](amazon_elastic_load_balancing/errors/add_listener_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_listener_certificates(body: ActionDescribeListenerCertificatesRequest | ActionDescribeListenerCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeListenerCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the default certificate and the certificate list for the specified HTTPS or TLS listener. If the default certificate is also in the certificate list, it appears twice in the results (once with IsDefault set to true and once with IsDefault set to false). For more information, see SSL certificates in the Application Load Balancers Guide or Server certificates in the Network Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listener_certificate.with_raw_response.describe_listener_certificates(
    ActionDescribeListenerCertificatesRequest(listener_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeListenerCertificatesErrorBody
```

**Async**

```python
result = await async_client.listener_certificate.with_raw_response.describe_listener_certificates(
    ActionDescribeListenerCertificatesRequest(listener_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeListenerCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeListenerCertificatesRequest](amazon_elastic_load_balancing/models/action_describe_listener_certificates_request.py) \| [ActionDescribeListenerCertificatesRequestDict](amazon_elastic_load_balancing/models/action_describe_listener_certificates_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeListenerCertificatesErrorBody](amazon_elastic_load_balancing/errors/describe_listener_certificates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeListenerCertificatesErrorBody](amazon_elastic_load_balancing/errors/describe_listener_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_listener_certificates(body: ActionRemoveListenerCertificatesRequest | ActionRemoveListenerCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveListenerCertificatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified certificate from the certificate list for the specified HTTPS or TLS listener.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listener_certificate.with_raw_response.remove_listener_certificates(
    ActionRemoveListenerCertificatesRequest(listener_arn="some example string", certificates=[Certificate()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveListenerCertificatesErrorBody
```

**Async**

```python
result = await async_client.listener_certificate.with_raw_response.remove_listener_certificates(
    ActionRemoveListenerCertificatesRequest(listener_arn="some example string", certificates=[Certificate()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveListenerCertificatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveListenerCertificatesRequest](amazon_elastic_load_balancing/models/action_remove_listener_certificates_request.py) \| [ActionRemoveListenerCertificatesRequestDict](amazon_elastic_load_balancing/models/action_remove_listener_certificates_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [RemoveListenerCertificatesErrorBody](amazon_elastic_load_balancing/errors/remove_listener_certificates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveListenerCertificatesErrorBody](amazon_elastic_load_balancing/errors/remove_listener_certificates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listeners

> Source: [Listeners](amazon_elastic_load_balancing/apis/listeners.py)

<details>
<summary><code>def create_listener(body: ActionCreateListenerRequest | ActionCreateListenerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateListenerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a listener for the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. For more information, see the following: Listeners for your Application Load Balancers Listeners for your Network Load Balancers Listeners for your Gateway Load Balancers This operation is idempotent, which means that it completes at most one time. If you attempt to create multiple listeners with the same settings, each call succeeds.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listeners.with_raw_response.create_listener(
    ActionCreateListenerRequest(load_balancer_arn="some example string", default_actions=[Action(type_=Type.FORWARD)])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateListenerErrorBody
```

**Async**

```python
result = await async_client.listeners.with_raw_response.create_listener(
    ActionCreateListenerRequest(load_balancer_arn="some example string", default_actions=[Action(type_=Type.FORWARD)])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateListenerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateListenerRequest](amazon_elastic_load_balancing/models/action_create_listener_request.py) \| [ActionCreateListenerRequestDict](amazon_elastic_load_balancing/models/action_create_listener_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [CreateListenerErrorBody](amazon_elastic_load_balancing/errors/create_listener_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateListenerErrorBody](amazon_elastic_load_balancing/errors/create_listener_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_listener(body: ActionDeleteListenerRequest | ActionDeleteListenerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteListenerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified listener. Alternatively, your listener is deleted when you delete the load balancer to which it is attached.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listeners.with_raw_response.delete_listener(
    ActionDeleteListenerRequest(listener_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteListenerErrorBody
```

**Async**

```python
result = await async_client.listeners.with_raw_response.delete_listener(
    ActionDeleteListenerRequest(listener_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteListenerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteListenerRequest](amazon_elastic_load_balancing/models/action_delete_listener_request.py) \| [ActionDeleteListenerRequestDict](amazon_elastic_load_balancing/models/action_delete_listener_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DeleteListenerErrorBody](amazon_elastic_load_balancing/errors/delete_listener_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteListenerErrorBody](amazon_elastic_load_balancing/errors/delete_listener_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_listeners(body: ActionDescribeListenersRequest | ActionDescribeListenersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeListenersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified listeners or the listeners for the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. You must specify either a load balancer or one or more listeners.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listeners.with_raw_response.describe_listeners(ActionDescribeListenersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeListenersErrorBody
```

**Async**

```python
result = await async_client.listeners.with_raw_response.describe_listeners(ActionDescribeListenersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeListenersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeListenersRequest](amazon_elastic_load_balancing/models/action_describe_listeners_request.py) \| [ActionDescribeListenersRequestDict](amazon_elastic_load_balancing/models/action_describe_listeners_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeListenersErrorBody](amazon_elastic_load_balancing/errors/describe_listeners_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeListenersErrorBody](amazon_elastic_load_balancing/errors/describe_listeners_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_listener(body: ActionModifyListenerRequest | ActionModifyListenerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyListenerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces the specified properties of the specified listener. Any properties that you do not specify remain unchanged. Changing the protocol from HTTPS to HTTP, or from TLS to TCP, removes the security policy and default certificate properties. If you change the protocol from HTTP to HTTPS, or from TCP to TLS, you must add the security policy and default certificate properties. To add an item to a list, remove an item from a list, or update an item in a list, you must provide the entire list. For example, to add an action, specify a list with the current actions plus the new action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listeners.with_raw_response.modify_listener(
    ActionModifyListenerRequest(listener_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyListenerErrorBody
```

**Async**

```python
result = await async_client.listeners.with_raw_response.modify_listener(
    ActionModifyListenerRequest(listener_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyListenerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyListenerRequest](amazon_elastic_load_balancing/models/action_modify_listener_request.py) \| [ActionModifyListenerRequestDict](amazon_elastic_load_balancing/models/action_modify_listener_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ModifyListenerErrorBody](amazon_elastic_load_balancing/errors/modify_listener_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyListenerErrorBody](amazon_elastic_load_balancing/errors/modify_listener_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LoadBalancerPolicy

> Source: [LoadBalancerPolicy](amazon_elastic_load_balancing/apis/load_balancer_policy.py)

<details>
<summary><code>def create_load_balancer_policy(body: ActionCreateLoadBalancerPolicyRequest | ActionCreateLoadBalancerPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLoadBalancerPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a policy with the specified attributes for the specified load balancer. Policies are settings that are saved for your load balancer and that can be applied to the listener or the application server, depending on the policy type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancer_policy.with_raw_response.create_load_balancer_policy(
    ActionCreateLoadBalancerPolicyRequest(
        load_balancer_name="some example string",
        policy_name="some example string",
        policy_type_name="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoadBalancerPolicyErrorBody
```

**Async**

```python
result = await async_client.load_balancer_policy.with_raw_response.create_load_balancer_policy(
    ActionCreateLoadBalancerPolicyRequest(
        load_balancer_name="some example string",
        policy_name="some example string",
        policy_type_name="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoadBalancerPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateLoadBalancerPolicyRequest](amazon_elastic_load_balancing/models/action_create_load_balancer_policy_request.py) \| [ActionCreateLoadBalancerPolicyRequestDict](amazon_elastic_load_balancing/models/action_create_load_balancer_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [CreateLoadBalancerPolicyErrorBody](amazon_elastic_load_balancing/errors/create_load_balancer_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLoadBalancerPolicyErrorBody](amazon_elastic_load_balancing/errors/create_load_balancer_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_load_balancer_policy(body: ActionDeleteLoadBalancerPolicyRequest | ActionDeleteLoadBalancerPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLoadBalancerPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified policy from the specified load balancer. This policy must not be enabled for any listeners.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancer_policy.with_raw_response.delete_load_balancer_policy(
    ActionDeleteLoadBalancerPolicyRequest(load_balancer_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoadBalancerPolicyErrorBody
```

**Async**

```python
result = await async_client.load_balancer_policy.with_raw_response.delete_load_balancer_policy(
    ActionDeleteLoadBalancerPolicyRequest(load_balancer_name="some example string", policy_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoadBalancerPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteLoadBalancerPolicyRequest](amazon_elastic_load_balancing/models/action_delete_load_balancer_policy_request.py) \| [ActionDeleteLoadBalancerPolicyRequestDict](amazon_elastic_load_balancing/models/action_delete_load_balancer_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DeleteLoadBalancerPolicyErrorBody](amazon_elastic_load_balancing/errors/delete_load_balancer_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLoadBalancerPolicyErrorBody](amazon_elastic_load_balancing/errors/delete_load_balancer_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_load_balancer_policies(body: ActionDescribeLoadBalancerPoliciesRequest | ActionDescribeLoadBalancerPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLoadBalancerPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified policies. If you specify a load balancer name, the action returns the descriptions of all policies created for the load balancer. If you specify a policy name associated with your load balancer, the action returns the description of that policy. If you don't specify a load balancer name, the action returns descriptions of the specified sample policies, or descriptions of all sample policies. The names of the sample policies have the ELBSample- prefix.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancer_policy.with_raw_response.describe_load_balancer_policies(
    ActionDescribeLoadBalancerPoliciesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancerPoliciesErrorBody
```

**Async**

```python
result = await async_client.load_balancer_policy.with_raw_response.describe_load_balancer_policies(
    ActionDescribeLoadBalancerPoliciesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancerPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeLoadBalancerPoliciesRequest](amazon_elastic_load_balancing/models/action_describe_load_balancer_policies_request.py) \| [ActionDescribeLoadBalancerPoliciesRequestDict](amazon_elastic_load_balancing/models/action_describe_load_balancer_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeLoadBalancerPoliciesErrorBody](amazon_elastic_load_balancing/errors/describe_load_balancer_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLoadBalancerPoliciesErrorBody](amazon_elastic_load_balancing/errors/describe_load_balancer_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_load_balancer_policies_for_backend_server(body: ActionSetLoadBalancerPoliciesForBackendServerRequest | ActionSetLoadBalancerPoliciesForBackendServerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetLoadBalancerPoliciesForBackendServerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces the set of policies associated with the specified port on which the EC2 instance is listening with a new set of policies. At this time, only the back-end server authentication policy type can be applied to the instance ports; this policy type is composed of multiple public key policies. Each time you use SetLoadBalancerPoliciesForBackendServer to enable the policies, use the PolicyNames parameter to list the policies that you want to enable. You can use DescribeLoadBalancers or DescribeLoadBalancerPolicies to verify that the policy is associated with the EC2 instance. For more information about enabling back-end instance authentication, see Configure Back-end Instance Authentication in the Classic Load Balancers Guide. For more information about Proxy Protocol, see Configure Proxy Protocol Support in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancer_policy.with_raw_response.set_load_balancer_policies_for_backend_server(
    ActionSetLoadBalancerPoliciesForBackendServerRequest(
        load_balancer_name="some example string", instance_port=1, policy_names=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetLoadBalancerPoliciesForBackendServerErrorBody
```

**Async**

```python
result = await async_client.load_balancer_policy.with_raw_response.set_load_balancer_policies_for_backend_server(
    ActionSetLoadBalancerPoliciesForBackendServerRequest(
        load_balancer_name="some example string", instance_port=1, policy_names=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetLoadBalancerPoliciesForBackendServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetLoadBalancerPoliciesForBackendServerRequest](amazon_elastic_load_balancing/models/action_set_load_balancer_policies_for_backend_server_request.py) \| [ActionSetLoadBalancerPoliciesForBackendServerRequestDict](amazon_elastic_load_balancing/models/action_set_load_balancer_policies_for_backend_server_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [SetLoadBalancerPoliciesForBackendServerErrorBody](amazon_elastic_load_balancing/errors/set_load_balancer_policies_for_backend_server_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetLoadBalancerPoliciesForBackendServerErrorBody](amazon_elastic_load_balancing/errors/set_load_balancer_policies_for_backend_server_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LoadBalancers

> Source: [LoadBalancers](amazon_elastic_load_balancing/apis/load_balancers.py)

<details>
<summary><code>def attach_load_balancer_to_subnets(body: ActionAttachLoadBalancerToSubnetsRequest | ActionAttachLoadBalancerToSubnetsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AttachLoadBalancerToSubnetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more subnets to the set of configured subnets for the specified load balancer. The load balancer evenly distributes requests across all registered subnets. For more information, see Add or Remove Subnets for Your Load Balancer in a VPC in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.attach_load_balancer_to_subnets(
    ActionAttachLoadBalancerToSubnetsRequest(load_balancer_name="some example string", subnets=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachLoadBalancerToSubnetsErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.attach_load_balancer_to_subnets(
    ActionAttachLoadBalancerToSubnetsRequest(load_balancer_name="some example string", subnets=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AttachLoadBalancerToSubnetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAttachLoadBalancerToSubnetsRequest](amazon_elastic_load_balancing/models/action_attach_load_balancer_to_subnets_request.py) \| [ActionAttachLoadBalancerToSubnetsRequestDict](amazon_elastic_load_balancing/models/action_attach_load_balancer_to_subnets_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [AttachLoadBalancerToSubnetsErrorBody](amazon_elastic_load_balancing/errors/attach_load_balancer_to_subnets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AttachLoadBalancerToSubnetsErrorBody](amazon_elastic_load_balancing/errors/attach_load_balancer_to_subnets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_load_balancer(body: ActionCreateLoadBalancerRequest | ActionCreateLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. For more information, see the following: Application Load Balancers Network Load Balancers Gateway Load Balancers This operation is idempotent, which means that it completes at most one time. If you attempt to create multiple load balancers with the same settings, each call succeeds.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.create_load_balancer(
    ActionCreateLoadBalancerRequest(name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.create_load_balancer(
    ActionCreateLoadBalancerRequest(name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateLoadBalancerRequest](amazon_elastic_load_balancing/models/action_create_load_balancer_request.py) \| [ActionCreateLoadBalancerRequestDict](amazon_elastic_load_balancing/models/action_create_load_balancer_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [CreateLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/create_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/create_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_load_balancer(body: ActionDeleteLoadBalancerRequest | ActionDeleteLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. Deleting a load balancer also deletes its listeners. You can't delete a load balancer if deletion protection is enabled. If the load balancer does not exist or has already been deleted, the call succeeds. Deleting a load balancer does not affect its registered targets. For example, your EC2 instances continue to run and are still registered to their target groups. If you no longer need these EC2 instances, you can stop or terminate them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.delete_load_balancer(
    ActionDeleteLoadBalancerRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.delete_load_balancer(
    ActionDeleteLoadBalancerRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteLoadBalancerRequest](amazon_elastic_load_balancing/models/action_delete_load_balancer_request.py) \| [ActionDeleteLoadBalancerRequestDict](amazon_elastic_load_balancing/models/action_delete_load_balancer_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DeleteLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/delete_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/delete_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_load_balancers(body: ActionDescribeLoadBalancersRequest | ActionDescribeLoadBalancersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLoadBalancersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified load balancers or all of your load balancers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.describe_load_balancers(ActionDescribeLoadBalancersRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancersErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.describe_load_balancers(
    ActionDescribeLoadBalancersRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeLoadBalancersRequest](amazon_elastic_load_balancing/models/action_describe_load_balancers_request.py) \| [ActionDescribeLoadBalancersRequestDict](amazon_elastic_load_balancing/models/action_describe_load_balancers_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeLoadBalancersErrorBody](amazon_elastic_load_balancing/errors/describe_load_balancers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLoadBalancersErrorBody](amazon_elastic_load_balancing/errors/describe_load_balancers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_load_balancer_from_subnets(body: ActionDetachLoadBalancerFromSubnetsRequest | ActionDetachLoadBalancerFromSubnetsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachLoadBalancerFromSubnetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified subnets from the set of configured subnets for the load balancer. After a subnet is removed, all EC2 instances registered with the load balancer in the removed subnet go into the OutOfService state. Then, the load balancer balances the traffic among the remaining routable subnets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.detach_load_balancer_from_subnets(
    ActionDetachLoadBalancerFromSubnetsRequest(
        load_balancer_name="some example string", subnets=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachLoadBalancerFromSubnetsErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.detach_load_balancer_from_subnets(
    ActionDetachLoadBalancerFromSubnetsRequest(
        load_balancer_name="some example string", subnets=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachLoadBalancerFromSubnetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDetachLoadBalancerFromSubnetsRequest](amazon_elastic_load_balancing/models/action_detach_load_balancer_from_subnets_request.py) \| [ActionDetachLoadBalancerFromSubnetsRequestDict](amazon_elastic_load_balancing/models/action_detach_load_balancer_from_subnets_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DetachLoadBalancerFromSubnetsErrorBody](amazon_elastic_load_balancing/errors/detach_load_balancer_from_subnets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachLoadBalancerFromSubnetsErrorBody](amazon_elastic_load_balancing/errors/detach_load_balancer_from_subnets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_load_balancer_attributes(body: ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyLoadBalancerAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified attributes of the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. If any of the specified attributes can't be modified as requested, the call fails. Any existing attributes that you do not modify retain their current values.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.load_balancers.with_raw_response.modify_load_balancer_attributes(
    ActionModifyLoadBalancerAttributesRequest(
        load_balancer_arn="some example string", attributes=[LoadBalancerAttribute()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyLoadBalancerAttributesErrorBody
```

**Async**

```python
result = await async_client.load_balancers.with_raw_response.modify_load_balancer_attributes(
    ActionModifyLoadBalancerAttributesRequest(
        load_balancer_arn="some example string", attributes=[LoadBalancerAttribute()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyLoadBalancerAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyLoadBalancerAttributesRequest](amazon_elastic_load_balancing/models/action_modify_load_balancer_attributes_request.py) \| [ActionModifyLoadBalancerAttributesRequestDict](amazon_elastic_load_balancing/models/action_modify_load_balancer_attributes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ModifyLoadBalancerAttributesErrorBody](amazon_elastic_load_balancing/errors/modify_load_balancer_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyLoadBalancerAttributesErrorBody](amazon_elastic_load_balancing/errors/modify_load_balancer_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_elastic_load_balancing/apis/operations.py)

<details>
<summary><code>def apply_security_groups_to_load_balancer(body: ActionApplySecurityGroupsToLoadBalancerRequest | ActionApplySecurityGroupsToLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ApplySecurityGroupsToLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates one or more security groups with your load balancer in a virtual private cloud (VPC). The specified security groups override the previously associated security groups. For more information, see Security Groups for Load Balancers in a VPC in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.apply_security_groups_to_load_balancer(
    ActionApplySecurityGroupsToLoadBalancerRequest(
        load_balancer_name="some example string", security_groups=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApplySecurityGroupsToLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.apply_security_groups_to_load_balancer(
    ActionApplySecurityGroupsToLoadBalancerRequest(
        load_balancer_name="some example string", security_groups=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ApplySecurityGroupsToLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionApplySecurityGroupsToLoadBalancerRequest](amazon_elastic_load_balancing/models/action_apply_security_groups_to_load_balancer_request.py) \| [ActionApplySecurityGroupsToLoadBalancerRequestDict](amazon_elastic_load_balancing/models/action_apply_security_groups_to_load_balancer_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ApplySecurityGroupsToLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/apply_security_groups_to_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ApplySecurityGroupsToLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/apply_security_groups_to_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def configure_health_check(body: ActionConfigureHealthCheckRequest | ActionConfigureHealthCheckRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfigureHealthCheckErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Specifies the health check settings to use when evaluating the health state of your EC2 instances. For more information, see Configure Health Checks for Your Load Balancer in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.configure_health_check(
    ActionConfigureHealthCheckRequest(
        load_balancer_name="some example string",
        health_check=HealthCheck(
            target="some example string", interval=1, timeout=1, unhealthy_threshold=1, healthy_threshold=1
        ),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfigureHealthCheckErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.configure_health_check(
    ActionConfigureHealthCheckRequest(
        load_balancer_name="some example string",
        health_check=HealthCheck(
            target="some example string", interval=1, timeout=1, unhealthy_threshold=1, healthy_threshold=1
        ),
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfigureHealthCheckErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionConfigureHealthCheckRequest](amazon_elastic_load_balancing/models/action_configure_health_check_request.py) \| [ActionConfigureHealthCheckRequestDict](amazon_elastic_load_balancing/models/action_configure_health_check_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ConfigureHealthCheckErrorBody](amazon_elastic_load_balancing/errors/configure_health_check_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfigureHealthCheckErrorBody](amazon_elastic_load_balancing/errors/configure_health_check_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_app_cookie_stickiness_policy(body: ActionCreateAppCookieStickinessPolicyRequest | ActionCreateAppCookieStickinessPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAppCookieStickinessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a stickiness policy with sticky session lifetimes that follow that of an application-generated cookie. This policy can be associated only with HTTP/HTTPS listeners. This policy is similar to the policy created by CreateLBCookieStickinessPolicy, except that the lifetime of the special Elastic Load Balancing cookie, AWSELB, follows the lifetime of the application-generated cookie specified in the policy configuration. The load balancer only inserts a new stickiness cookie when the application response includes a new application cookie. If the application cookie is explicitly removed or expires, the session stops being sticky until a new application cookie is issued. For more information, see Application-Controlled Session Stickiness in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_app_cookie_stickiness_policy(
    ActionCreateAppCookieStickinessPolicyRequest(
        load_balancer_name="some example string", policy_name="some example string", cookie_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAppCookieStickinessPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_app_cookie_stickiness_policy(
    ActionCreateAppCookieStickinessPolicyRequest(
        load_balancer_name="some example string", policy_name="some example string", cookie_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAppCookieStickinessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateAppCookieStickinessPolicyRequest](amazon_elastic_load_balancing/models/action_create_app_cookie_stickiness_policy_request.py) \| [ActionCreateAppCookieStickinessPolicyRequestDict](amazon_elastic_load_balancing/models/action_create_app_cookie_stickiness_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [CreateAppCookieStickinessPolicyErrorBody](amazon_elastic_load_balancing/errors/create_app_cookie_stickiness_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAppCookieStickinessPolicyErrorBody](amazon_elastic_load_balancing/errors/create_app_cookie_stickiness_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_lb_cookie_stickiness_policy(body: ActionCreateLbCookieStickinessPolicyRequest | ActionCreateLbCookieStickinessPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLbCookieStickinessPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a stickiness policy with sticky session lifetimes controlled by the lifetime of the browser (user-agent) or a specified expiration period. This policy can be associated only with HTTP/HTTPS listeners. When a load balancer implements this policy, the load balancer uses a special cookie to track the instance for each request. When the load balancer receives a request, it first checks to see if this cookie is present in the request. If so, the load balancer sends the request to the application server specified in the cookie. If not, the load balancer sends the request to a server that is chosen based on the existing load-balancing algorithm. A cookie is inserted into the response for binding subsequent requests from the same user to that server. The validity of the cookie is based on the cookie expiration time, which is specified in the policy configuration. For more information, see Duration-Based Session Stickiness in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_lb_cookie_stickiness_policy(
    ActionCreateLbCookieStickinessPolicyRequest(
        load_balancer_name="some example string", policy_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLbCookieStickinessPolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_lb_cookie_stickiness_policy(
    ActionCreateLbCookieStickinessPolicyRequest(
        load_balancer_name="some example string", policy_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLbCookieStickinessPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateLbCookieStickinessPolicyRequest](amazon_elastic_load_balancing/models/action_create_lb_cookie_stickiness_policy_request.py) \| [ActionCreateLbCookieStickinessPolicyRequestDict](amazon_elastic_load_balancing/models/action_create_lb_cookie_stickiness_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [CreateLbCookieStickinessPolicyErrorBody](amazon_elastic_load_balancing/errors/create_lb_cookie_stickiness_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLbCookieStickinessPolicyErrorBody](amazon_elastic_load_balancing/errors/create_lb_cookie_stickiness_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_load_balancer_listeners(body: ActionCreateLoadBalancerListenersRequest | ActionCreateLoadBalancerListenersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateLoadBalancerListenersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates one or more listeners for the specified load balancer. If a listener with the specified port does not already exist, it is created; otherwise, the properties of the new listener must match the properties of the existing listener. For more information, see Listeners for Your Classic Load Balancer in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_load_balancer_listeners(
    ActionCreateLoadBalancerListenersRequest(
        load_balancer_name="some example string",
        listeners=[ElasticloadbalancingListener(protocol="some example string", load_balancer_port=1, instance_port=1)],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoadBalancerListenersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_load_balancer_listeners(
    ActionCreateLoadBalancerListenersRequest(
        load_balancer_name="some example string",
        listeners=[ElasticloadbalancingListener(protocol="some example string", load_balancer_port=1, instance_port=1)],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoadBalancerListenersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateLoadBalancerListenersRequest](amazon_elastic_load_balancing/models/action_create_load_balancer_listeners_request.py) \| [ActionCreateLoadBalancerListenersRequestDict](amazon_elastic_load_balancing/models/action_create_load_balancer_listeners_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [CreateLoadBalancerListenersErrorBody](amazon_elastic_load_balancing/errors/create_load_balancer_listeners_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateLoadBalancerListenersErrorBody](amazon_elastic_load_balancing/errors/create_load_balancer_listeners_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_load_balancer_listeners(body: ActionDeleteLoadBalancerListenersRequest | ActionDeleteLoadBalancerListenersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLoadBalancerListenersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified listeners from the specified load balancer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_load_balancer_listeners(
    ActionDeleteLoadBalancerListenersRequest(load_balancer_name="some example string", load_balancer_ports=[1])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoadBalancerListenersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_load_balancer_listeners(
    ActionDeleteLoadBalancerListenersRequest(load_balancer_name="some example string", load_balancer_ports=[1])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoadBalancerListenersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteLoadBalancerListenersRequest](amazon_elastic_load_balancing/models/action_delete_load_balancer_listeners_request.py) \| [ActionDeleteLoadBalancerListenersRequestDict](amazon_elastic_load_balancing/models/action_delete_load_balancer_listeners_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DeleteLoadBalancerListenersErrorBody](amazon_elastic_load_balancing/errors/delete_load_balancer_listeners_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLoadBalancerListenersErrorBody](amazon_elastic_load_balancing/errors/delete_load_balancer_listeners_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_shared_trust_store_association(body: ActionDeleteSharedTrustStoreAssociationRequest | ActionDeleteSharedTrustStoreAssociationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSharedTrustStoreAssociationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a shared trust store association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_shared_trust_store_association(
    ActionDeleteSharedTrustStoreAssociationRequest(
        trust_store_arn="some example string", resource_arn="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSharedTrustStoreAssociationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_shared_trust_store_association(
    ActionDeleteSharedTrustStoreAssociationRequest(
        trust_store_arn="some example string", resource_arn="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSharedTrustStoreAssociationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteSharedTrustStoreAssociationRequest](amazon_elastic_load_balancing/models/action_delete_shared_trust_store_association_request.py) \| [ActionDeleteSharedTrustStoreAssociationRequestDict](amazon_elastic_load_balancing/models/action_delete_shared_trust_store_association_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DeleteSharedTrustStoreAssociationErrorBody](amazon_elastic_load_balancing/errors/delete_shared_trust_store_association_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSharedTrustStoreAssociationErrorBody](amazon_elastic_load_balancing/errors/delete_shared_trust_store_association_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deregister_instances_from_load_balancer(body: ActionDeregisterInstancesFromLoadBalancerRequest | ActionDeregisterInstancesFromLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterInstancesFromLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deregisters the specified instances from the specified load balancer. After the instance is deregistered, it no longer receives traffic from the load balancer. You can use DescribeLoadBalancers to verify that the instance is deregistered from the load balancer. For more information, see Register or De-Register EC2 Instances in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.deregister_instances_from_load_balancer(
    ActionDeregisterInstancesFromLoadBalancerRequest(load_balancer_name="some example string", instances=[Instance()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterInstancesFromLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.deregister_instances_from_load_balancer(
    ActionDeregisterInstancesFromLoadBalancerRequest(load_balancer_name="some example string", instances=[Instance()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterInstancesFromLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeregisterInstancesFromLoadBalancerRequest](amazon_elastic_load_balancing/models/action_deregister_instances_from_load_balancer_request.py) \| [ActionDeregisterInstancesFromLoadBalancerRequestDict](amazon_elastic_load_balancing/models/action_deregister_instances_from_load_balancer_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DeregisterInstancesFromLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/deregister_instances_from_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterInstancesFromLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/deregister_instances_from_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_account_limits(body: ActionDescribeAccountLimitsRequest | ActionDescribeAccountLimitsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the current Elastic Load Balancing resource limits for your Amazon Web Services account. For more information, see the following: Quotas for your Application Load Balancers Quotas for your Network Load Balancers Quotas for your Gateway Load Balancers

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_account_limits(ActionDescribeAccountLimitsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_account_limits(ActionDescribeAccountLimitsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeAccountLimitsRequest](amazon_elastic_load_balancing/models/action_describe_account_limits_request.py) \| [ActionDescribeAccountLimitsRequestDict](amazon_elastic_load_balancing/models/action_describe_account_limits_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [RawError](amazon_elastic_load_balancing/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_capacity_reservation(body: ActionDescribeCapacityReservationRequest | ActionDescribeCapacityReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeCapacityReservationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the capacity reservation status for the specified load balancer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_capacity_reservation(
    ActionDescribeCapacityReservationRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCapacityReservationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_capacity_reservation(
    ActionDescribeCapacityReservationRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeCapacityReservationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeCapacityReservationRequest](amazon_elastic_load_balancing/models/action_describe_capacity_reservation_request.py) \| [ActionDescribeCapacityReservationRequestDict](amazon_elastic_load_balancing/models/action_describe_capacity_reservation_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeCapacityReservationErrorBody](amazon_elastic_load_balancing/errors/describe_capacity_reservation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeCapacityReservationErrorBody](amazon_elastic_load_balancing/errors/describe_capacity_reservation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_instance_health(body: ActionDescribeInstanceHealthRequest | ActionDescribeInstanceHealthRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeInstanceHealthErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the state of the specified instances with respect to the specified load balancer. If no instances are specified, the call describes the state of all instances that are currently registered with the load balancer. If instances are specified, their state is returned even if they are no longer registered with the load balancer. The state of terminated instances is not returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_instance_health(
    ActionDescribeInstanceHealthRequest(load_balancer_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInstanceHealthErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_instance_health(
    ActionDescribeInstanceHealthRequest(load_balancer_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeInstanceHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeInstanceHealthRequest](amazon_elastic_load_balancing/models/action_describe_instance_health_request.py) \| [ActionDescribeInstanceHealthRequestDict](amazon_elastic_load_balancing/models/action_describe_instance_health_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeInstanceHealthErrorBody](amazon_elastic_load_balancing/errors/describe_instance_health_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeInstanceHealthErrorBody](amazon_elastic_load_balancing/errors/describe_instance_health_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_listener_attributes(body: ActionDescribeListenerAttributesRequest | ActionDescribeListenerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeListenerAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the attributes for the specified listener.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_listener_attributes(
    ActionDescribeListenerAttributesRequest(listener_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeListenerAttributesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_listener_attributes(
    ActionDescribeListenerAttributesRequest(listener_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeListenerAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeListenerAttributesRequest](amazon_elastic_load_balancing/models/action_describe_listener_attributes_request.py) \| [ActionDescribeListenerAttributesRequestDict](amazon_elastic_load_balancing/models/action_describe_listener_attributes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeListenerAttributesErrorBody](amazon_elastic_load_balancing/errors/describe_listener_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeListenerAttributesErrorBody](amazon_elastic_load_balancing/errors/describe_listener_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_load_balancer_attributes(body: ActionDescribeLoadBalancerAttributesRequest | ActionDescribeLoadBalancerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLoadBalancerAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the attributes for the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. For more information, see the following: Load balancer attributes in the Application Load Balancers Guide Load balancer attributes in the Network Load Balancers Guide Load balancer attributes in the Gateway Load Balancers Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_load_balancer_attributes(
    ActionDescribeLoadBalancerAttributesRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancerAttributesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_load_balancer_attributes(
    ActionDescribeLoadBalancerAttributesRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancerAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeLoadBalancerAttributesRequest](amazon_elastic_load_balancing/models/action_describe_load_balancer_attributes_request.py) \| [ActionDescribeLoadBalancerAttributesRequestDict](amazon_elastic_load_balancing/models/action_describe_load_balancer_attributes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeLoadBalancerAttributesErrorBody](amazon_elastic_load_balancing/errors/describe_load_balancer_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLoadBalancerAttributesErrorBody](amazon_elastic_load_balancing/errors/describe_load_balancer_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_load_balancer_policy_types(body: ActionDescribeLoadBalancerPolicyTypesRequest | ActionDescribeLoadBalancerPolicyTypesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeLoadBalancerPolicyTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified load balancer policy types or all load balancer policy types. The description of each type indicates how it can be used. For example, some policies can be used only with layer 7 listeners, some policies can be used only with layer 4 listeners, and some policies can be used only with your EC2 instances. You can use CreateLoadBalancerPolicy to create a policy configuration for any of these policy types. Then, depending on the policy type, use either SetLoadBalancerPoliciesOfListener or SetLoadBalancerPoliciesForBackendServer to set the policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_load_balancer_policy_types(
    ActionDescribeLoadBalancerPolicyTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancerPolicyTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_load_balancer_policy_types(
    ActionDescribeLoadBalancerPolicyTypesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeLoadBalancerPolicyTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeLoadBalancerPolicyTypesRequest](amazon_elastic_load_balancing/models/action_describe_load_balancer_policy_types_request.py) \| [ActionDescribeLoadBalancerPolicyTypesRequestDict](amazon_elastic_load_balancing/models/action_describe_load_balancer_policy_types_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeLoadBalancerPolicyTypesErrorBody](amazon_elastic_load_balancing/errors/describe_load_balancer_policy_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeLoadBalancerPolicyTypesErrorBody](amazon_elastic_load_balancing/errors/describe_load_balancer_policy_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_ssl_policies(body: ActionDescribeSslPoliciesRequest | ActionDescribeSslPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeSslPoliciesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified policies or all policies used for SSL negotiation. For more information, see Security policies in the Application Load Balancers Guide and Security policies in the Network Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_ssl_policies(ActionDescribeSslPoliciesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSslPoliciesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_ssl_policies(ActionDescribeSslPoliciesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeSslPoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeSslPoliciesRequest](amazon_elastic_load_balancing/models/action_describe_ssl_policies_request.py) \| [ActionDescribeSslPoliciesRequestDict](amazon_elastic_load_balancing/models/action_describe_ssl_policies_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeSslPoliciesErrorBody](amazon_elastic_load_balancing/errors/describe_ssl_policies_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeSslPoliciesErrorBody](amazon_elastic_load_balancing/errors/describe_ssl_policies_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_target_group_attributes(body: ActionDescribeTargetGroupAttributesRequest | ActionDescribeTargetGroupAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTargetGroupAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the attributes for the specified target group. For more information, see the following: Target group attributes in the Application Load Balancers Guide Target group attributes in the Network Load Balancers Guide Target group attributes in the Gateway Load Balancers Guide

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_target_group_attributes(
    ActionDescribeTargetGroupAttributesRequest(target_group_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTargetGroupAttributesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_target_group_attributes(
    ActionDescribeTargetGroupAttributesRequest(target_group_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTargetGroupAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTargetGroupAttributesRequest](amazon_elastic_load_balancing/models/action_describe_target_group_attributes_request.py) \| [ActionDescribeTargetGroupAttributesRequestDict](amazon_elastic_load_balancing/models/action_describe_target_group_attributes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeTargetGroupAttributesErrorBody](amazon_elastic_load_balancing/errors/describe_target_group_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTargetGroupAttributesErrorBody](amazon_elastic_load_balancing/errors/describe_target_group_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_target_health(body: ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTargetHealthErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the health of the specified targets or all of your targets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_target_health(
    ActionDescribeTargetHealthRequest(target_group_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTargetHealthErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_target_health(
    ActionDescribeTargetHealthRequest(target_group_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTargetHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTargetHealthRequest](amazon_elastic_load_balancing/models/action_describe_target_health_request.py) \| [ActionDescribeTargetHealthRequestDict](amazon_elastic_load_balancing/models/action_describe_target_health_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeTargetHealthErrorBody](amazon_elastic_load_balancing/errors/describe_target_health_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTargetHealthErrorBody](amazon_elastic_load_balancing/errors/describe_target_health_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_trust_store_associations(body: ActionDescribeTrustStoreAssociationsRequest | ActionDescribeTrustStoreAssociationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTrustStoreAssociationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes all resources associated with the specified trust store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_trust_store_associations(
    ActionDescribeTrustStoreAssociationsRequest(trust_store_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrustStoreAssociationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_trust_store_associations(
    ActionDescribeTrustStoreAssociationsRequest(trust_store_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrustStoreAssociationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTrustStoreAssociationsRequest](amazon_elastic_load_balancing/models/action_describe_trust_store_associations_request.py) \| [ActionDescribeTrustStoreAssociationsRequestDict](amazon_elastic_load_balancing/models/action_describe_trust_store_associations_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeTrustStoreAssociationsErrorBody](amazon_elastic_load_balancing/errors/describe_trust_store_associations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTrustStoreAssociationsErrorBody](amazon_elastic_load_balancing/errors/describe_trust_store_associations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_availability_zones_for_load_balancer(body: ActionDisableAvailabilityZonesForLoadBalancerRequest | ActionDisableAvailabilityZonesForLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisableAvailabilityZonesForLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified Availability Zones from the set of Availability Zones for the specified load balancer in EC2-Classic or a default VPC. For load balancers in a non-default VPC, use DetachLoadBalancerFromSubnets. There must be at least one Availability Zone registered with a load balancer at all times. After an Availability Zone is removed, all instances registered with the load balancer that are in the removed Availability Zone go into the OutOfService state. Then, the load balancer attempts to equally balance the traffic among its remaining Availability Zones. For more information, see Add or Remove Availability Zones in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disable_availability_zones_for_load_balancer(
    ActionDisableAvailabilityZonesForLoadBalancerRequest(
        load_balancer_name="some example string", availability_zones=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableAvailabilityZonesForLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disable_availability_zones_for_load_balancer(
    ActionDisableAvailabilityZonesForLoadBalancerRequest(
        load_balancer_name="some example string", availability_zones=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisableAvailabilityZonesForLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDisableAvailabilityZonesForLoadBalancerRequest](amazon_elastic_load_balancing/models/action_disable_availability_zones_for_load_balancer_request.py) \| [ActionDisableAvailabilityZonesForLoadBalancerRequestDict](amazon_elastic_load_balancing/models/action_disable_availability_zones_for_load_balancer_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DisableAvailabilityZonesForLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/disable_availability_zones_for_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisableAvailabilityZonesForLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/disable_availability_zones_for_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_availability_zones_for_load_balancer(body: ActionEnableAvailabilityZonesForLoadBalancerRequest | ActionEnableAvailabilityZonesForLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, EnableAvailabilityZonesForLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified Availability Zones to the set of Availability Zones for the specified load balancer in EC2-Classic or a default VPC. For load balancers in a non-default VPC, use AttachLoadBalancerToSubnets. The load balancer evenly distributes requests across all its registered Availability Zones that contain instances. For more information, see Add or Remove Availability Zones in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.enable_availability_zones_for_load_balancer(
    ActionEnableAvailabilityZonesForLoadBalancerRequest(
        load_balancer_name="some example string", availability_zones=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableAvailabilityZonesForLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.enable_availability_zones_for_load_balancer(
    ActionEnableAvailabilityZonesForLoadBalancerRequest(
        load_balancer_name="some example string", availability_zones=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EnableAvailabilityZonesForLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionEnableAvailabilityZonesForLoadBalancerRequest](amazon_elastic_load_balancing/models/action_enable_availability_zones_for_load_balancer_request.py) \| [ActionEnableAvailabilityZonesForLoadBalancerRequestDict](amazon_elastic_load_balancing/models/action_enable_availability_zones_for_load_balancer_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [EnableAvailabilityZonesForLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/enable_availability_zones_for_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[EnableAvailabilityZonesForLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/enable_availability_zones_for_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_policy(body: ActionGetResourcePolicyRequest | ActionGetResourcePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResourcePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the resource policy for a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_resource_policy(
    ActionGetResourcePolicyRequest(resource_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_resource_policy(
    ActionGetResourcePolicyRequest(resource_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetResourcePolicyRequest](amazon_elastic_load_balancing/models/action_get_resource_policy_request.py) \| [ActionGetResourcePolicyRequestDict](amazon_elastic_load_balancing/models/action_get_resource_policy_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [GetResourcePolicyErrorBody](amazon_elastic_load_balancing/errors/get_resource_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResourcePolicyErrorBody](amazon_elastic_load_balancing/errors/get_resource_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trust_store_ca_certificates_bundle(body: ActionGetTrustStoreCaCertificatesBundleRequest | ActionGetTrustStoreCaCertificatesBundleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTrustStoreCaCertificatesBundleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the ca certificate bundle. This action returns a pre-signed S3 URI which is active for ten minutes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_trust_store_ca_certificates_bundle(
    ActionGetTrustStoreCaCertificatesBundleRequest(trust_store_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustStoreCaCertificatesBundleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_trust_store_ca_certificates_bundle(
    ActionGetTrustStoreCaCertificatesBundleRequest(trust_store_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustStoreCaCertificatesBundleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetTrustStoreCaCertificatesBundleRequest](amazon_elastic_load_balancing/models/action_get_trust_store_ca_certificates_bundle_request.py) \| [ActionGetTrustStoreCaCertificatesBundleRequestDict](amazon_elastic_load_balancing/models/action_get_trust_store_ca_certificates_bundle_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [GetTrustStoreCaCertificatesBundleErrorBody](amazon_elastic_load_balancing/errors/get_trust_store_ca_certificates_bundle_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTrustStoreCaCertificatesBundleErrorBody](amazon_elastic_load_balancing/errors/get_trust_store_ca_certificates_bundle_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trust_store_revocation_content(body: ActionGetTrustStoreRevocationContentRequest | ActionGetTrustStoreRevocationContentRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTrustStoreRevocationContentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the specified revocation file. This action returns a pre-signed S3 URI which is active for ten minutes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_trust_store_revocation_content(
    ActionGetTrustStoreRevocationContentRequest(trust_store_arn="some example string", revocation_id=1)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustStoreRevocationContentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_trust_store_revocation_content(
    ActionGetTrustStoreRevocationContentRequest(trust_store_arn="some example string", revocation_id=1)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTrustStoreRevocationContentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionGetTrustStoreRevocationContentRequest](amazon_elastic_load_balancing/models/action_get_trust_store_revocation_content_request.py) \| [ActionGetTrustStoreRevocationContentRequestDict](amazon_elastic_load_balancing/models/action_get_trust_store_revocation_content_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [GetTrustStoreRevocationContentErrorBody](amazon_elastic_load_balancing/errors/get_trust_store_revocation_content_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTrustStoreRevocationContentErrorBody](amazon_elastic_load_balancing/errors/get_trust_store_revocation_content_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_capacity_reservation(body: ActionModifyCapacityReservationRequest | ActionModifyCapacityReservationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyCapacityReservationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the capacity reservation of the specified load balancer. When modifying capacity reservation, you must include at least one MinimumLoadBalancerCapacity or ResetCapacityReservation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_capacity_reservation(
    ActionModifyCapacityReservationRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyCapacityReservationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_capacity_reservation(
    ActionModifyCapacityReservationRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyCapacityReservationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyCapacityReservationRequest](amazon_elastic_load_balancing/models/action_modify_capacity_reservation_request.py) \| [ActionModifyCapacityReservationRequestDict](amazon_elastic_load_balancing/models/action_modify_capacity_reservation_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ModifyCapacityReservationErrorBody](amazon_elastic_load_balancing/errors/modify_capacity_reservation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyCapacityReservationErrorBody](amazon_elastic_load_balancing/errors/modify_capacity_reservation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_ip_pools(body: ActionModifyIpPoolsRequest | ActionModifyIpPoolsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyIpPoolsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

[Application Load Balancers] Modify the IP pool associated to a load balancer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_ip_pools(
    ActionModifyIpPoolsRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyIpPoolsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_ip_pools(
    ActionModifyIpPoolsRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyIpPoolsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyIpPoolsRequest](amazon_elastic_load_balancing/models/action_modify_ip_pools_request.py) \| [ActionModifyIpPoolsRequestDict](amazon_elastic_load_balancing/models/action_modify_ip_pools_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ModifyIpPoolsErrorBody](amazon_elastic_load_balancing/errors/modify_ip_pools_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyIpPoolsErrorBody](amazon_elastic_load_balancing/errors/modify_ip_pools_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_listener_attributes(body: ActionModifyListenerAttributesRequest | ActionModifyListenerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyListenerAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified attributes of the specified listener.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_listener_attributes(
    ActionModifyListenerAttributesRequest(listener_arn="some example string", attributes=[ListenerAttribute()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyListenerAttributesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_listener_attributes(
    ActionModifyListenerAttributesRequest(listener_arn="some example string", attributes=[ListenerAttribute()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyListenerAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyListenerAttributesRequest](amazon_elastic_load_balancing/models/action_modify_listener_attributes_request.py) \| [ActionModifyListenerAttributesRequestDict](amazon_elastic_load_balancing/models/action_modify_listener_attributes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ModifyListenerAttributesErrorBody](amazon_elastic_load_balancing/errors/modify_listener_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyListenerAttributesErrorBody](amazon_elastic_load_balancing/errors/modify_listener_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_load_balancer_attributes2(body: ActionModifyLoadBalancerAttributesRequest | ActionModifyLoadBalancerAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyLoadBalancerAttributes2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified attributes of the specified Application Load Balancer, Network Load Balancer, or Gateway Load Balancer. If any of the specified attributes can't be modified as requested, the call fails. Any existing attributes that you do not modify retain their current values.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_load_balancer_attributes2(
    ActionModifyLoadBalancerAttributesRequest(
        load_balancer_arn="some example string", attributes=[LoadBalancerAttribute()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyLoadBalancerAttributes2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_load_balancer_attributes2(
    ActionModifyLoadBalancerAttributesRequest(
        load_balancer_arn="some example string", attributes=[LoadBalancerAttribute()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyLoadBalancerAttributes2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyLoadBalancerAttributesRequest](amazon_elastic_load_balancing/models/action_modify_load_balancer_attributes_request.py) \| [ActionModifyLoadBalancerAttributesRequestDict](amazon_elastic_load_balancing/models/action_modify_load_balancer_attributes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ModifyLoadBalancerAttributes2ErrorBody](amazon_elastic_load_balancing/errors/modify_load_balancer_attributes2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyLoadBalancerAttributes2ErrorBody](amazon_elastic_load_balancing/errors/modify_load_balancer_attributes2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_target_group_attributes(body: ActionModifyTargetGroupAttributesRequest | ActionModifyTargetGroupAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyTargetGroupAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the specified attributes of the specified target group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_target_group_attributes(
    ActionModifyTargetGroupAttributesRequest(
        target_group_arn="some example string", attributes=[TargetGroupAttribute()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyTargetGroupAttributesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_target_group_attributes(
    ActionModifyTargetGroupAttributesRequest(
        target_group_arn="some example string", attributes=[TargetGroupAttribute()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyTargetGroupAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyTargetGroupAttributesRequest](amazon_elastic_load_balancing/models/action_modify_target_group_attributes_request.py) \| [ActionModifyTargetGroupAttributesRequestDict](amazon_elastic_load_balancing/models/action_modify_target_group_attributes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ModifyTargetGroupAttributesErrorBody](amazon_elastic_load_balancing/errors/modify_target_group_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyTargetGroupAttributesErrorBody](amazon_elastic_load_balancing/errors/modify_target_group_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_instances_with_load_balancer(body: ActionRegisterInstancesWithLoadBalancerRequest | ActionRegisterInstancesWithLoadBalancerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterInstancesWithLoadBalancerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified instances to the specified load balancer. The instance must be a running instance in the same network as the load balancer (EC2-Classic or the same VPC). If you have EC2-Classic instances and a load balancer in a VPC with ClassicLink enabled, you can link the EC2-Classic instances to that VPC and then register the linked EC2-Classic instances with the load balancer in the VPC. Note that RegisterInstanceWithLoadBalancer completes when the request has been registered. Instance registration takes a little time to complete. To check the state of the registered instances, use DescribeLoadBalancers or DescribeInstanceHealth. After the instance is registered, it starts receiving traffic and requests from the load balancer. Any instance that is not in one of the Availability Zones registered for the load balancer is moved to the OutOfService state. If an Availability Zone is added to the load balancer later, any instances registered with the load balancer move to the InService state. To deregister instances from a load balancer, use DeregisterInstancesFromLoadBalancer. For more information, see Register or De-Register EC2 Instances in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.register_instances_with_load_balancer(
    ActionRegisterInstancesWithLoadBalancerRequest(load_balancer_name="some example string", instances=[Instance()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterInstancesWithLoadBalancerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.register_instances_with_load_balancer(
    ActionRegisterInstancesWithLoadBalancerRequest(load_balancer_name="some example string", instances=[Instance()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterInstancesWithLoadBalancerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRegisterInstancesWithLoadBalancerRequest](amazon_elastic_load_balancing/models/action_register_instances_with_load_balancer_request.py) \| [ActionRegisterInstancesWithLoadBalancerRequestDict](amazon_elastic_load_balancing/models/action_register_instances_with_load_balancer_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [RegisterInstancesWithLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/register_instances_with_load_balancer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterInstancesWithLoadBalancerErrorBody](amazon_elastic_load_balancing/errors/register_instances_with_load_balancer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_ip_address_type(body: ActionSetIpAddressTypeRequest | ActionSetIpAddressTypeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetIpAddressTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the type of IP addresses used by the subnets of the specified load balancer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_ip_address_type(
    ActionSetIpAddressTypeRequest(load_balancer_arn="some example string", ip_address_type=IpAddressTypeDualstack.IPV4)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetIpAddressTypeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_ip_address_type(
    ActionSetIpAddressTypeRequest(load_balancer_arn="some example string", ip_address_type=IpAddressTypeDualstack.IPV4)
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetIpAddressTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetIpAddressTypeRequest](amazon_elastic_load_balancing/models/action_set_ip_address_type_request.py) \| [ActionSetIpAddressTypeRequestDict](amazon_elastic_load_balancing/models/action_set_ip_address_type_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [SetIpAddressTypeErrorBody](amazon_elastic_load_balancing/errors/set_ip_address_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetIpAddressTypeErrorBody](amazon_elastic_load_balancing/errors/set_ip_address_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_load_balancer_listener_ssl_certificate(body: ActionSetLoadBalancerListenerSslCertificateRequest | ActionSetLoadBalancerListenerSslCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetLoadBalancerListenerSslCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the certificate that terminates the specified listener's SSL connections. The specified certificate replaces any prior certificate that was used on the same load balancer and port. For more information about updating your SSL certificate, see Replace the SSL Certificate for Your Load Balancer in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_load_balancer_listener_ssl_certificate(
    ActionSetLoadBalancerListenerSslCertificateRequest(
        load_balancer_name="some example string", load_balancer_port=1, ssl_certificate_id="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetLoadBalancerListenerSslCertificateErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_load_balancer_listener_ssl_certificate(
    ActionSetLoadBalancerListenerSslCertificateRequest(
        load_balancer_name="some example string", load_balancer_port=1, ssl_certificate_id="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetLoadBalancerListenerSslCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetLoadBalancerListenerSslCertificateRequest](amazon_elastic_load_balancing/models/action_set_load_balancer_listener_ssl_certificate_request.py) \| [ActionSetLoadBalancerListenerSslCertificateRequestDict](amazon_elastic_load_balancing/models/action_set_load_balancer_listener_ssl_certificate_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [SetLoadBalancerListenerSslCertificateErrorBody](amazon_elastic_load_balancing/errors/set_load_balancer_listener_ssl_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetLoadBalancerListenerSslCertificateErrorBody](amazon_elastic_load_balancing/errors/set_load_balancer_listener_ssl_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_load_balancer_policies_of_listener(body: ActionSetLoadBalancerPoliciesOfListenerRequest | ActionSetLoadBalancerPoliciesOfListenerRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetLoadBalancerPoliciesOfListenerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces the current set of policies for the specified load balancer port with the specified set of policies. To enable back-end server authentication, use SetLoadBalancerPoliciesForBackendServer. For more information about setting policies, see Update the SSL Negotiation Configuration, Duration-Based Session Stickiness, and Application-Controlled Session Stickiness in the Classic Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_load_balancer_policies_of_listener(
    ActionSetLoadBalancerPoliciesOfListenerRequest(
        load_balancer_name="some example string", load_balancer_port=1, policy_names=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetLoadBalancerPoliciesOfListenerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_load_balancer_policies_of_listener(
    ActionSetLoadBalancerPoliciesOfListenerRequest(
        load_balancer_name="some example string", load_balancer_port=1, policy_names=["some example string"]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetLoadBalancerPoliciesOfListenerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetLoadBalancerPoliciesOfListenerRequest](amazon_elastic_load_balancing/models/action_set_load_balancer_policies_of_listener_request.py) \| [ActionSetLoadBalancerPoliciesOfListenerRequestDict](amazon_elastic_load_balancing/models/action_set_load_balancer_policies_of_listener_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [SetLoadBalancerPoliciesOfListenerErrorBody](amazon_elastic_load_balancing/errors/set_load_balancer_policies_of_listener_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetLoadBalancerPoliciesOfListenerErrorBody](amazon_elastic_load_balancing/errors/set_load_balancer_policies_of_listener_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_rule_priorities(body: ActionSetRulePrioritiesRequest | ActionSetRulePrioritiesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetRulePrioritiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the priorities of the specified rules. You can reorder the rules as long as there are no priority conflicts in the new order. Any existing rules that you do not specify retain their current priority.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_rule_priorities(
    ActionSetRulePrioritiesRequest(rule_priorities=[RulePriorityPair()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetRulePrioritiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_rule_priorities(
    ActionSetRulePrioritiesRequest(rule_priorities=[RulePriorityPair()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetRulePrioritiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetRulePrioritiesRequest](amazon_elastic_load_balancing/models/action_set_rule_priorities_request.py) \| [ActionSetRulePrioritiesRequestDict](amazon_elastic_load_balancing/models/action_set_rule_priorities_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [SetRulePrioritiesErrorBody](amazon_elastic_load_balancing/errors/set_rule_priorities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetRulePrioritiesErrorBody](amazon_elastic_load_balancing/errors/set_rule_priorities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_security_groups(body: ActionSetSecurityGroupsRequest | ActionSetSecurityGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetSecurityGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified security groups with the specified Application Load Balancer or Network Load Balancer. The specified security groups override the previously associated security groups. You can't perform this operation on a Network Load Balancer unless you specified a security group for the load balancer when you created it. You can't associate a security group with a Gateway Load Balancer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_security_groups(
    ActionSetSecurityGroupsRequest(load_balancer_arn="some example string", security_groups=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetSecurityGroupsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_security_groups(
    ActionSetSecurityGroupsRequest(load_balancer_arn="some example string", security_groups=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetSecurityGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetSecurityGroupsRequest](amazon_elastic_load_balancing/models/action_set_security_groups_request.py) \| [ActionSetSecurityGroupsRequestDict](amazon_elastic_load_balancing/models/action_set_security_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [SetSecurityGroupsErrorBody](amazon_elastic_load_balancing/errors/set_security_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetSecurityGroupsErrorBody](amazon_elastic_load_balancing/errors/set_security_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_subnets(body: ActionSetSubnetsRequest | ActionSetSubnetsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetSubnetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the Availability Zones for the specified public subnets for the specified Application Load Balancer, Network Load Balancer or Gateway Load Balancer. The specified subnets replace the previously enabled subnets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_subnets(
    ActionSetSubnetsRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetSubnetsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_subnets(
    ActionSetSubnetsRequest(load_balancer_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetSubnetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSetSubnetsRequest](amazon_elastic_load_balancing/models/action_set_subnets_request.py) \| [ActionSetSubnetsRequestDict](amazon_elastic_load_balancing/models/action_set_subnets_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [SetSubnetsErrorBody](amazon_elastic_load_balancing/errors/set_subnets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetSubnetsErrorBody](amazon_elastic_load_balancing/errors/set_subnets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Rules

> Source: [Rules](amazon_elastic_load_balancing/apis/rules.py)

<details>
<summary><code>def create_rule(body: ActionCreateRuleRequest | ActionCreateRuleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a rule for the specified listener. The listener must be associated with an Application Load Balancer or a dual-stack Network Load Balancer. Each rule consists of a priority, one or more actions, and one or more conditions. Rules are evaluated in priority order, from the lowest value to the highest value. When the conditions for a rule are met, its actions are performed. If the conditions for no rules are met, the actions for the default rule are performed. For more information, see Listener rules in the Application Load Balancers Guide or Listener rules in the Network Load Balancers Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.create_rule(
    ActionCreateRuleRequest(
        listener_arn="some example string",
        conditions=[RuleCondition()],
        priority=1,
        actions=[Action(type_=Type.FORWARD)],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.create_rule(
    ActionCreateRuleRequest(
        listener_arn="some example string",
        conditions=[RuleCondition()],
        priority=1,
        actions=[Action(type_=Type.FORWARD)],
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateRuleRequest](amazon_elastic_load_balancing/models/action_create_rule_request.py) \| [ActionCreateRuleRequestDict](amazon_elastic_load_balancing/models/action_create_rule_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [CreateRuleErrorBody](amazon_elastic_load_balancing/errors/create_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRuleErrorBody](amazon_elastic_load_balancing/errors/create_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_rule(body: ActionDeleteRuleRequest | ActionDeleteRuleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified rule. You can't delete the default rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.delete_rule(ActionDeleteRuleRequest(rule_arn="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.delete_rule(ActionDeleteRuleRequest(rule_arn="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteRuleRequest](amazon_elastic_load_balancing/models/action_delete_rule_request.py) \| [ActionDeleteRuleRequestDict](amazon_elastic_load_balancing/models/action_delete_rule_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DeleteRuleErrorBody](amazon_elastic_load_balancing/errors/delete_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRuleErrorBody](amazon_elastic_load_balancing/errors/delete_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_rules(body: ActionDescribeRulesRequest | ActionDescribeRulesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified rules or the rules for the specified listener. You must specify either a listener or rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.describe_rules(ActionDescribeRulesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRulesErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.describe_rules(ActionDescribeRulesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeRulesRequest](amazon_elastic_load_balancing/models/action_describe_rules_request.py) \| [ActionDescribeRulesRequestDict](amazon_elastic_load_balancing/models/action_describe_rules_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeRulesErrorBody](amazon_elastic_load_balancing/errors/describe_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRulesErrorBody](amazon_elastic_load_balancing/errors/describe_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_rule(body: ActionModifyRuleRequest | ActionModifyRuleRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces the specified properties of the specified rule. Any properties that you do not specify are unchanged. To add an item to a list, remove an item from a list, or update an item in a list, you must provide the entire list. For example, to add an action, specify a list with the current actions plus the new action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.modify_rule(ActionModifyRuleRequest(rule_arn="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.modify_rule(ActionModifyRuleRequest(rule_arn="some example string"))
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyRuleRequest](amazon_elastic_load_balancing/models/action_modify_rule_request.py) \| [ActionModifyRuleRequestDict](amazon_elastic_load_balancing/models/action_modify_rule_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ModifyRuleErrorBody](amazon_elastic_load_balancing/errors/modify_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyRuleErrorBody](amazon_elastic_load_balancing/errors/modify_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TagApi

> Source: [TagApi](amazon_elastic_load_balancing/apis/tag_api.py)

<details>
<summary><code>def add_tags(body: ActionAddTagsRequest | ActionAddTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified tags to the specified Elastic Load Balancing resource. You can tag your Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups, trust stores, listeners, and rules. Each tag consists of a key and an optional value. If a resource already has a tag with the same key, AddTags updates its value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.add_tags(
    ActionAddTagsRequest(resource_arns=["some example string"], tags=[TagModel(key="some example string")])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.add_tags(
    ActionAddTagsRequest(resource_arns=["some example string"], tags=[TagModel(key="some example string")])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddTagsRequest](amazon_elastic_load_balancing/models/action_add_tags_request.py) \| [ActionAddTagsRequestDict](amazon_elastic_load_balancing/models/action_add_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [AddTagsErrorBody](amazon_elastic_load_balancing/errors/add_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddTagsErrorBody](amazon_elastic_load_balancing/errors/add_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_tags(body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the tags for the specified Elastic Load Balancing resources. You can describe the tags for one or more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups, listeners, or rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.describe_tags(
    ActionDescribeTagsRequest(resource_arns=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTagsErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.describe_tags(
    ActionDescribeTagsRequest(resource_arns=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTagsRequest](amazon_elastic_load_balancing/models/action_describe_tags_request.py) \| [ActionDescribeTagsRequestDict](amazon_elastic_load_balancing/models/action_describe_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeTagsErrorBody](amazon_elastic_load_balancing/errors/describe_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTagsErrorBody](amazon_elastic_load_balancing/errors/describe_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags(body: ActionRemoveTagsRequest | ActionRemoveTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the specified Elastic Load Balancing resources. You can remove the tags for one or more Application Load Balancers, Network Load Balancers, Gateway Load Balancers, target groups, listeners, or rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tag_api.with_raw_response.remove_tags(
    ActionRemoveTagsRequest(resource_arns=["some example string"], tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsErrorBody
```

**Async**

```python
result = await async_client.tag_api.with_raw_response.remove_tags(
    ActionRemoveTagsRequest(resource_arns=["some example string"], tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveTagsRequest](amazon_elastic_load_balancing/models/action_remove_tags_request.py) \| [ActionRemoveTagsRequestDict](amazon_elastic_load_balancing/models/action_remove_tags_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [RemoveTagsErrorBody](amazon_elastic_load_balancing/errors/remove_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTagsErrorBody](amazon_elastic_load_balancing/errors/remove_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TargetGroups

> Source: [TargetGroups](amazon_elastic_load_balancing/apis/target_groups.py)

<details>
<summary><code>def create_target_group(body: ActionCreateTargetGroupRequest | ActionCreateTargetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTargetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a target group. For more information, see the following: Target groups for your Application Load Balancers Target groups for your Network Load Balancers Target groups for your Gateway Load Balancers This operation is idempotent, which means that it completes at most one time. If you attempt to create multiple target groups with the same settings, each call succeeds.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.target_groups.with_raw_response.create_target_group(
    ActionCreateTargetGroupRequest(name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTargetGroupErrorBody
```

**Async**

```python
result = await async_client.target_groups.with_raw_response.create_target_group(
    ActionCreateTargetGroupRequest(name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTargetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateTargetGroupRequest](amazon_elastic_load_balancing/models/action_create_target_group_request.py) \| [ActionCreateTargetGroupRequestDict](amazon_elastic_load_balancing/models/action_create_target_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [CreateTargetGroupErrorBody](amazon_elastic_load_balancing/errors/create_target_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTargetGroupErrorBody](amazon_elastic_load_balancing/errors/create_target_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_target_group(body: ActionDeleteTargetGroupRequest | ActionDeleteTargetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTargetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified target group. You can delete a target group if it is not referenced by any actions. Deleting a target group also deletes any associated health checks. Deleting a target group does not affect its registered targets. For example, any EC2 instances continue to run until you stop or terminate them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.target_groups.with_raw_response.delete_target_group(
    ActionDeleteTargetGroupRequest(target_group_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTargetGroupErrorBody
```

**Async**

```python
result = await async_client.target_groups.with_raw_response.delete_target_group(
    ActionDeleteTargetGroupRequest(target_group_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTargetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteTargetGroupRequest](amazon_elastic_load_balancing/models/action_delete_target_group_request.py) \| [ActionDeleteTargetGroupRequestDict](amazon_elastic_load_balancing/models/action_delete_target_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DeleteTargetGroupErrorBody](amazon_elastic_load_balancing/errors/delete_target_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTargetGroupErrorBody](amazon_elastic_load_balancing/errors/delete_target_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_target_groups(body: ActionDescribeTargetGroupsRequest | ActionDescribeTargetGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTargetGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the specified target groups or all of your target groups. By default, all target groups are described. Alternatively, you can specify one of the following to filter the results: the ARN of the load balancer, the names of one or more target groups, or the ARNs of one or more target groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.target_groups.with_raw_response.describe_target_groups(ActionDescribeTargetGroupsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTargetGroupsErrorBody
```

**Async**

```python
result = await async_client.target_groups.with_raw_response.describe_target_groups(ActionDescribeTargetGroupsRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTargetGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTargetGroupsRequest](amazon_elastic_load_balancing/models/action_describe_target_groups_request.py) \| [ActionDescribeTargetGroupsRequestDict](amazon_elastic_load_balancing/models/action_describe_target_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeTargetGroupsErrorBody](amazon_elastic_load_balancing/errors/describe_target_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTargetGroupsErrorBody](amazon_elastic_load_balancing/errors/describe_target_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_target_group(body: ActionModifyTargetGroupRequest | ActionModifyTargetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyTargetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the health checks used when evaluating the health state of the targets in the specified target group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.target_groups.with_raw_response.modify_target_group(
    ActionModifyTargetGroupRequest(target_group_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyTargetGroupErrorBody
```

**Async**

```python
result = await async_client.target_groups.with_raw_response.modify_target_group(
    ActionModifyTargetGroupRequest(target_group_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyTargetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyTargetGroupRequest](amazon_elastic_load_balancing/models/action_modify_target_group_request.py) \| [ActionModifyTargetGroupRequestDict](amazon_elastic_load_balancing/models/action_modify_target_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ModifyTargetGroupErrorBody](amazon_elastic_load_balancing/errors/modify_target_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyTargetGroupErrorBody](amazon_elastic_load_balancing/errors/modify_target_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Targets

> Source: [Targets](amazon_elastic_load_balancing/apis/targets.py)

<details>
<summary><code>def deregister_targets(body: ActionDeregisterTargetsRequest | ActionDeregisterTargetsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterTargetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deregisters the specified targets from the specified target group. After the targets are deregistered, they no longer receive traffic from the load balancer. The load balancer stops sending requests to targets that are deregistering, but uses connection draining to ensure that in-flight traffic completes on the existing connections. This deregistration delay is configured by default but can be updated for each target group. For more information, see the following: Deregistration delay in the Application Load Balancers User Guide Deregistration delay in the Network Load Balancers User Guide Deregistration delay in the Gateway Load Balancers User Guide Note: If the specified target does not exist, the action returns successfully.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targets.with_raw_response.deregister_targets(
    ActionDeregisterTargetsRequest(
        target_group_arn="some example string", targets=[TargetDescription(id="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterTargetsErrorBody
```

**Async**

```python
result = await async_client.targets.with_raw_response.deregister_targets(
    ActionDeregisterTargetsRequest(
        target_group_arn="some example string", targets=[TargetDescription(id="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeregisterTargetsRequest](amazon_elastic_load_balancing/models/action_deregister_targets_request.py) \| [ActionDeregisterTargetsRequestDict](amazon_elastic_load_balancing/models/action_deregister_targets_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DeregisterTargetsErrorBody](amazon_elastic_load_balancing/errors/deregister_targets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterTargetsErrorBody](amazon_elastic_load_balancing/errors/deregister_targets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_target_health2(body: ActionDescribeTargetHealthRequest | ActionDescribeTargetHealthRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTargetHealth2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the health of the specified targets or all of your targets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targets.with_raw_response.describe_target_health2(
    ActionDescribeTargetHealthRequest(target_group_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTargetHealth2ErrorBody
```

**Async**

```python
result = await async_client.targets.with_raw_response.describe_target_health2(
    ActionDescribeTargetHealthRequest(target_group_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTargetHealth2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTargetHealthRequest](amazon_elastic_load_balancing/models/action_describe_target_health_request.py) \| [ActionDescribeTargetHealthRequestDict](amazon_elastic_load_balancing/models/action_describe_target_health_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeTargetHealth2ErrorBody](amazon_elastic_load_balancing/errors/describe_target_health2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTargetHealth2ErrorBody](amazon_elastic_load_balancing/errors/describe_target_health2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_targets(body: ActionRegisterTargetsRequest | ActionRegisterTargetsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterTargetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers the specified targets with the specified target group. If the target is an EC2 instance, it must be in the running state when you register it. By default, the load balancer routes requests to registered targets using the protocol and port for the target group. Alternatively, you can override the port for a target when you register it. You can register each EC2 instance or IP address with the same target group multiple times using different ports. For more information, see the following: Register targets for your Application Load Balancer Register targets for your Network Load Balancer Register targets for your Gateway Load Balancer

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.targets.with_raw_response.register_targets(
    ActionRegisterTargetsRequest(
        target_group_arn="some example string", targets=[TargetDescription(id="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterTargetsErrorBody
```

**Async**

```python
result = await async_client.targets.with_raw_response.register_targets(
    ActionRegisterTargetsRequest(
        target_group_arn="some example string", targets=[TargetDescription(id="some example string")]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRegisterTargetsRequest](amazon_elastic_load_balancing/models/action_register_targets_request.py) \| [ActionRegisterTargetsRequestDict](amazon_elastic_load_balancing/models/action_register_targets_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [RegisterTargetsErrorBody](amazon_elastic_load_balancing/errors/register_targets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterTargetsErrorBody](amazon_elastic_load_balancing/errors/register_targets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TrustStoreApi

> Source: [TrustStoreApi](amazon_elastic_load_balancing/apis/trust_store_api.py)

<details>
<summary><code>def create_trust_store(body: ActionCreateTrustStoreRequest | ActionCreateTrustStoreRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTrustStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a trust store. For more information, see Mutual TLS for Application Load Balancers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_store_api.with_raw_response.create_trust_store(
    ActionCreateTrustStoreRequest(
        name="some example string",
        ca_certificates_bundle_s3_bucket="some example string",
        ca_certificates_bundle_s3_key="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrustStoreErrorBody
```

**Async**

```python
result = await async_client.trust_store_api.with_raw_response.create_trust_store(
    ActionCreateTrustStoreRequest(
        name="some example string",
        ca_certificates_bundle_s3_bucket="some example string",
        ca_certificates_bundle_s3_key="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTrustStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateTrustStoreRequest](amazon_elastic_load_balancing/models/action_create_trust_store_request.py) \| [ActionCreateTrustStoreRequestDict](amazon_elastic_load_balancing/models/action_create_trust_store_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [CreateTrustStoreErrorBody](amazon_elastic_load_balancing/errors/create_trust_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTrustStoreErrorBody](amazon_elastic_load_balancing/errors/create_trust_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_trust_store(body: ActionDeleteTrustStoreRequest | ActionDeleteTrustStoreRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTrustStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a trust store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_store_api.with_raw_response.delete_trust_store(
    ActionDeleteTrustStoreRequest(trust_store_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustStoreErrorBody
```

**Async**

```python
result = await async_client.trust_store_api.with_raw_response.delete_trust_store(
    ActionDeleteTrustStoreRequest(trust_store_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTrustStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteTrustStoreRequest](amazon_elastic_load_balancing/models/action_delete_trust_store_request.py) \| [ActionDeleteTrustStoreRequestDict](amazon_elastic_load_balancing/models/action_delete_trust_store_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DeleteTrustStoreErrorBody](amazon_elastic_load_balancing/errors/delete_trust_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTrustStoreErrorBody](amazon_elastic_load_balancing/errors/delete_trust_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_trust_stores(body: ActionDescribeTrustStoresRequest | ActionDescribeTrustStoresRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTrustStoresErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes all trust stores for the specified account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_store_api.with_raw_response.describe_trust_stores(ActionDescribeTrustStoresRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrustStoresErrorBody
```

**Async**

```python
result = await async_client.trust_store_api.with_raw_response.describe_trust_stores(ActionDescribeTrustStoresRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrustStoresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTrustStoresRequest](amazon_elastic_load_balancing/models/action_describe_trust_stores_request.py) \| [ActionDescribeTrustStoresRequestDict](amazon_elastic_load_balancing/models/action_describe_trust_stores_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeTrustStoresErrorBody](amazon_elastic_load_balancing/errors/describe_trust_stores_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTrustStoresErrorBody](amazon_elastic_load_balancing/errors/describe_trust_stores_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_trust_store(body: ActionModifyTrustStoreRequest | ActionModifyTrustStoreRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyTrustStoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update the ca certificate bundle for the specified trust store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_store_api.with_raw_response.modify_trust_store(
    ActionModifyTrustStoreRequest(
        trust_store_arn="some example string",
        ca_certificates_bundle_s3_bucket="some example string",
        ca_certificates_bundle_s3_key="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyTrustStoreErrorBody
```

**Async**

```python
result = await async_client.trust_store_api.with_raw_response.modify_trust_store(
    ActionModifyTrustStoreRequest(
        trust_store_arn="some example string",
        ca_certificates_bundle_s3_bucket="some example string",
        ca_certificates_bundle_s3_key="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyTrustStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyTrustStoreRequest](amazon_elastic_load_balancing/models/action_modify_trust_store_request.py) \| [ActionModifyTrustStoreRequestDict](amazon_elastic_load_balancing/models/action_modify_trust_store_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [ModifyTrustStoreErrorBody](amazon_elastic_load_balancing/errors/modify_trust_store_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyTrustStoreErrorBody](amazon_elastic_load_balancing/errors/modify_trust_store_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TrustStoreRevocationApi

> Source: [TrustStoreRevocationApi](amazon_elastic_load_balancing/apis/trust_store_revocation_api.py)

<details>
<summary><code>def add_trust_store_revocations(body: ActionAddTrustStoreRevocationsRequest | ActionAddTrustStoreRevocationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddTrustStoreRevocationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified revocation file to the specified trust store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_store_revocation_api.with_raw_response.add_trust_store_revocations(
    ActionAddTrustStoreRevocationsRequest(trust_store_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTrustStoreRevocationsErrorBody
```

**Async**

```python
result = await async_client.trust_store_revocation_api.with_raw_response.add_trust_store_revocations(
    ActionAddTrustStoreRevocationsRequest(trust_store_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTrustStoreRevocationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddTrustStoreRevocationsRequest](amazon_elastic_load_balancing/models/action_add_trust_store_revocations_request.py) \| [ActionAddTrustStoreRevocationsRequestDict](amazon_elastic_load_balancing/models/action_add_trust_store_revocations_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [AddTrustStoreRevocationsErrorBody](amazon_elastic_load_balancing/errors/add_trust_store_revocations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddTrustStoreRevocationsErrorBody](amazon_elastic_load_balancing/errors/add_trust_store_revocations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_trust_store_revocations(body: ActionDescribeTrustStoreRevocationsRequest | ActionDescribeTrustStoreRevocationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTrustStoreRevocationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the revocation files in use by the specified trust store or revocation files.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_store_revocation_api.with_raw_response.describe_trust_store_revocations(
    ActionDescribeTrustStoreRevocationsRequest(trust_store_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrustStoreRevocationsErrorBody
```

**Async**

```python
result = await async_client.trust_store_revocation_api.with_raw_response.describe_trust_store_revocations(
    ActionDescribeTrustStoreRevocationsRequest(trust_store_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTrustStoreRevocationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeTrustStoreRevocationsRequest](amazon_elastic_load_balancing/models/action_describe_trust_store_revocations_request.py) \| [ActionDescribeTrustStoreRevocationsRequestDict](amazon_elastic_load_balancing/models/action_describe_trust_store_revocations_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [DescribeTrustStoreRevocationsErrorBody](amazon_elastic_load_balancing/errors/describe_trust_store_revocations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTrustStoreRevocationsErrorBody](amazon_elastic_load_balancing/errors/describe_trust_store_revocations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_trust_store_revocations(body: ActionRemoveTrustStoreRevocationsRequest | ActionRemoveTrustStoreRevocationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTrustStoreRevocationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified revocation file from the specified trust store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.trust_store_revocation_api.with_raw_response.remove_trust_store_revocations(
    ActionRemoveTrustStoreRevocationsRequest(trust_store_arn="some example string", revocation_ids=[1])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTrustStoreRevocationsErrorBody
```

**Async**

```python
result = await async_client.trust_store_revocation_api.with_raw_response.remove_trust_store_revocations(
    ActionRemoveTrustStoreRevocationsRequest(trust_store_arn="some example string", revocation_ids=[1])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTrustStoreRevocationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveTrustStoreRevocationsRequest](amazon_elastic_load_balancing/models/action_remove_trust_store_revocations_request.py) \| [ActionRemoveTrustStoreRevocationsRequestDict](amazon_elastic_load_balancing/models/action_remove_trust_store_revocations_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_elastic_load_balancing/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_elastic_load_balancing/core/results.py)&#91;None, [RemoveTrustStoreRevocationsErrorBody](amazon_elastic_load_balancing/errors/remove_trust_store_revocations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTrustStoreRevocationsErrorBody](amazon_elastic_load_balancing/errors/remove_trust_store_revocations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_elastic_load_balancing/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

