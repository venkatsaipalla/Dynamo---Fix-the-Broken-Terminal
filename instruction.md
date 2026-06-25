An Apache-style access log is at `/app/access.log`. Parse it and write a JSON summary to `/app/report.json`.

The report must be a JSON object with exactly these keys:
- `total_requests` (integer): number of non-empty log lines
- `unique_ips` (integer): number of distinct client IP addresses (first field on each line)
- `top_path` (string): the URL path requested most often (from the quoted request, e.g. `GET /index.html HTTP/1.1`)

Success criteria:
1. `/app/report.json` exists and contains valid JSON with keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` equals the count of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
