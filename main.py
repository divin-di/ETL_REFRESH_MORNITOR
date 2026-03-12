from monitors import check_refresh_status
from email_service import send_email


def run_monitor():

    try:
        failures, warnings, slow_jobs = check_refresh_status()

        # No alerts → exit quietly
        if not failures and not warnings and not slow_jobs:
            return

        message = "\nDATA REFRESH MONITORING ALERT\n"
        message += "==============================\n"

        # Failed Jobs
        if failures:
            message += "\nFAILED JOB\n"
            message += "-----------\n"

            for job, error in failures:
                message += f"{job} : {error}\n"

        # Warning Jobs
        if warnings:
            message += "\nWARNINGS\n"
            message += "-----------\n"

            for job, warning in warnings:
                message += f"{job} : {warning}\n"

        # Slow Jobs
        if slow_jobs:
            message += "\nLONG RUNNING JOBS\n"
            message += "-----------\n"

            for job, executed_time, expected_time in slow_jobs:
                message += (
                    f"{job} | Executed time: {executed_time} "
                    f"| Expected time: {expected_time}\n"
                )

        send_email(
            "DATA REFRESH ALERT",
            message
        )

    except Exception as e:
        # Critical monitoring failure alert
        send_email(
            "MONITORING SCRIPT FAILURE",
            f"Monitoring job crashed.\n\nError: {str(e)}"
        )


if __name__ == "__main__":
    run_monitor()