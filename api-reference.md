# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AirbyteClient](airbyte/client.py)

## WellKnown

> Source: [WellKnown](airbyte/apis/well_known.py)

<details>
<summary><code>def get_api_catalog(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.well_known.get_api_catalog()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.well_known.get_api_catalog()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](airbyte/core/exceptions.py)&#91;[RawError](airbyte/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## AirbyteMarketingSite

> Source: [AirbyteMarketingSite](airbyte/apis/airbyte_marketing_site.py)

<details>
<summary><code>def get_homepage(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.airbyte_marketing_site.get_homepage()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.airbyte_marketing_site.get_homepage()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](airbyte/core/exceptions.py)&#91;[RawError](airbyte/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## X402

> Source: [X402](airbyte/apis/x402.py)

<details>
<summary><code>def x402_discovery_probe(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.x402.x402_discovery_probe()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type X402DiscoveryProbeErrorBody
```

**Async**

```python
try:
    await async_client.x402.x402_discovery_probe()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type X402DiscoveryProbeErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](airbyte/core/exceptions.py)&#91;[X402DiscoveryProbeErrorBody](airbyte/errors/x402_discovery_probe_error.py)&#93;</code>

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

