from db import get_connection
from queries import GET_TODAY_REFRESH_STATUS


def check_refresh_status():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(GET_TODAY_REFRESH_STATUS)

    rows = cursor.fetchall()

    failures = []
    warnings = []
    slow_jobs = []

    for row in rows:

        job_name, status, start_time, end_time, executed_time, warning, error, expected_time = row

        status = status.upper() if status else ""

        # Failure detection
        if status in ("FAIL", "FAILED", "ERROR"):
            failures.append((job_name, error))

        # Warning detection
        elif status == "WARNING":
            warnings.append((job_name, warning))

        # Runtime anomaly detection
        if expected_time and executed_time > expected_time:
            slow_jobs.append((job_name, executed_time, expected_time))

    conn.close()

    return failures, warnings, slow_jobs