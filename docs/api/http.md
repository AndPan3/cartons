# HTTP utilities

[Documentation](../main.md) · [Examples](../examples.md) · [Server guide](../quickstart.md#servers) · [Reddit community](https://www.reddit.com/r/cartonspython/)

cartons provides a general-purpose HTTP request function built on Requests.

## request()

### What it does

Sends an HTTP request using the specified method and returns the selected part of the response.

Additional keyword arguments are passed directly to Requests.

### Parameters

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `method` | `str` | Yes | — | HTTP request method |
| `url` | `str` | Yes | — | Target URL |
| `output` | `str` | No | `"raw"` | Response output format |
| `**kwargs` | `Various` | No | — | Additional keyword arguments passed to Requests |

The default request timeout is 30 seconds. Supply `timeout` explicitly to override it.

### Supported outputs

| Output | Returns |
|---|---|
| `raw` | Original Requests response object |
| `json` | Decoded JSON |
| `text` | Response text |
| `bytes` | Response content as bytes |
| `status` | HTTP status code |
| `url` | Final response URL |
| `reason` | HTTP reason phrase |
| `headers` | Response headers |
| `encoding` | Response encoding or `None` |
| `croatia` | A small Easter egg |

### Example

```python
import cartons

status = cartons.request(
    method="GET",
    url="https://example.com",
    output="status",
    timeout=10
)

print(status)
```

### Returns

The return type depends on the selected output.

When `output="status"` is selected, HTTP error status codes are returned directly. Other network outputs raise HTTP exceptions for status codes in the 400–599 range.

### Common errors

- `ValueError` — Unsupported output format.
- `requests.exceptions.HTTPError` — HTTP error response.
- `requests.exceptions.Timeout` — Request timed out.
- `requests.exceptions.ConnectionError` — Connection failed.
- `requests.exceptions.JSONDecodeError` — Invalid JSON response when requesting JSON.

**Dependencies:** Requests | **Works offline:** With a reachable local endpoint

**External services:** The requested HTTP endpoint. The `croatia` Easter egg makes no network request.
