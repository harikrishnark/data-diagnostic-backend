-- 1. Find all critical Server Errors (HTTP 500+)
SELECT id, timestamp, endpoint, status_code, response_time_ms
FROM system_bottlenecks
WHERE issue_type = 'SERVER_ERROR'
ORDER BY timestamp DESC;

-- 2. Count the number of bottlenecks per endpoint
SELECT endpoint, COUNT(*) as defect_count
FROM system_bottlenecks
GROUP BY endpoint
ORDER BY defect_count DESC;

-- 3. Calculate average response time for Performance Timeouts
SELECT endpoint, AVG(response_time_ms) as avg_latency_ms
FROM system_bottlenecks
WHERE issue_type = 'PERFORMANCE_TIMEOUT'
GROUP BY endpoint
ORDER BY avg_latency_ms DESC;

-- 4. Find the most unstable endpoint (Highest combination of errors and timeouts)
SELECT endpoint, issue_type, COUNT(*) as incident_count
FROM system_bottlenecks
GROUP BY endpoint, issue_type
ORDER BY incident_count DESC
LIMIT 5;
