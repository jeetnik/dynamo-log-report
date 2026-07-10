Analyze the Apache-style access log at `/app/access.log` and write the result to `/app/report.json`.

Success criteria:

1. `/app/report.json` exists, is valid UTF-8, and parses as a JSON object containing exactly the keys `total_requests`, `unique_ips`, and `top_path`, with no additional keys. `total_requests` and `unique_ips` must be JSON integers, not booleans, and `top_path` must be a JSON string.
2. `total_requests` equals the number of non-empty records in `/app/access.log`. Count every record regardless of HTTP method or status code.
3. `unique_ips` equals the number of distinct client IP addresses, where the client IP is the first whitespace-delimited field of each non-empty record.
4. `top_path` equals the most frequently occurring request target, where the request target is the second whitespace-delimited token inside the quoted HTTP request of each non-empty record.
