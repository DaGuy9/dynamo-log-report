# Summarize the access log

The file `/app/access.log` contains a small Apache-style access log. Each non-empty line has the form:

```
<client-ip> - - [<timestamp>] "<METHOD> <path> HTTP/1.1" <status> <bytes>
```

Analyze the log and write a summary to `/app/report.json`.

`/app/report.json` must contain a single JSON object with exactly these three keys and no others:

- `total_requests` — a JSON integer: the number of non-empty lines in `/app/access.log` (each non-empty line is one request).
- `unique_ips` — a JSON integer: the number of distinct client IP addresses, where the client IP is the first whitespace-separated field of a line.
- `top_path` — a JSON string: the request path that appears on the most lines, where the path is the second whitespace-separated field inside the quoted request (e.g. `/index.html`). This log has a single most-frequent path, so no tie-breaking is required.

## Success criteria

1. `/app/report.json` exists and contains a single valid JSON object.
2. The object has exactly the keys `total_requests`, `unique_ips`, and `top_path` — none missing, no extras.
3. `total_requests` is a JSON integer equal to the number of non-empty lines in `/app/access.log`.
4. `unique_ips` is a JSON integer equal to the number of distinct client IP addresses in the log.
5. `top_path` is a JSON string equal to the most frequently requested path in the log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
