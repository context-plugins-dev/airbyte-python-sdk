# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AirbyteClient](airbyte/client.py)

## WellKnown

> Source: [WellKnown](airbyte/apis/well_known.py)

<details>
<summary><code>def get_api_catalog(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.well_known.with_raw_response.get_api_catalog()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.well_known.with_raw_response.get_api_catalog()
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
| <code>request_options</code> | <code>[RequestOptionsOrDict](airbyte/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](airbyte/core/results.py)&#91;None, [RawError](airbyte/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](airbyte/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## AirbyteMarketingSite

> Source: [AirbyteMarketingSite](airbyte/apis/airbyte_marketing_site.py)

<details>
<summary><code>def get_homepage(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.airbyte_marketing_site.with_raw_response.get_homepage()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.airbyte_marketing_site.with_raw_response.get_homepage()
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
| <code>request_options</code> | <code>[RequestOptionsOrDict](airbyte/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](airbyte/core/results.py)&#91;None, [RawError](airbyte/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](airbyte/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## X402

> Source: [X402](airbyte/apis/x402.py)

<details>
<summary><code>def x402_discovery_probe(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, X402DiscoveryProbeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns HTTP 402 with PAYMENT-REQUIRED for agent scanners. No charge on the marketing origin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.x402.with_raw_response.x402_discovery_probe()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type X402DiscoveryProbeErrorBody
```

**Async**

```python
result = await async_client.x402.with_raw_response.x402_discovery_probe()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type X402DiscoveryProbeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](airbyte/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](airbyte/core/results.py)&#91;None, [X402DiscoveryProbeErrorBody](airbyte/errors/x402_discovery_probe_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[X402DiscoveryProbeErrorBody](airbyte/errors/x402_discovery_probe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[RawError](airbyte/core/results.py)</code> |
| anything unmapped | <code>[RawError](airbyte/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

