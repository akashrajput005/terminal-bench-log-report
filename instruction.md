Analyze the access log at /app/access.log and write a JSON summary report to /app/report.json.

The report must contain the following fields:

1. total_requests: The total number of non-empty access log entries in /app/access.log.
2. unique_ips: The number of distinct client IP addresses found in /app/access.log.
3. top_path: The URL path with the highest number of requests in /app/access.log.

The output must be valid JSON and saved to /app/report.json.
