GET_TODAY_REFRESH_STATUS = """
WITH runtime_stats AS
(
    SELECT
        job_name,
        AVG(end_time - start_time) AS avg_runtime
    FROM refresh_history
    WHERE start_time > CURRENT_DATE - INTERVAL '60 days'
    AND status = 'SUCCESS'
    GROUP BY job_name
)

SELECT
    A.job_name,
    A.status,
    A.start_time,
    A.end_time,
    (A.end_time - A.start_time) AS executed_time,
    A.warning_message,
    A.error_message,
    runtime_stats.avg_runtime + INTERVAL '3 hours' AS expected_time
FROM refresh_history A
LEFT JOIN runtime_stats
    ON runtime_stats.job_name = A.job_name
WHERE A.run_date = CURRENT_DATE

"""