# ETL Refresh Monitor

**Python · PostgreSQL · SQL · Operational observability**

An exception-driven monitoring prototype that checks daily refresh history and identifies failed, warning and unusually slow jobs without generating routine success notifications.

## Architecture

```mermaid
flowchart LR
 A[PostgreSQL refresh_history] --> B[60-day successful runtime baseline]
 A --> C[Current-day runs]
 B --> D[Python classification]
 C --> D
 D --> E[Failures warnings slow jobs]
 E --> F[Alert message]
 F -.-> G[Email adapter not included]
```

## Detection rules

| Signal | Rule |
|---|---|
| Failure | FAIL, FAILED or ERROR |
| Warning | WARNING |
| Slow run | Executed duration exceeds historical average plus three hours |
| Healthy | No detected exceptions; exit quietly |

The SQL baseline uses successful runs within the preceding 60-day window and groups by job name. The current-day query uses run_date = CURRENT_DATE.

## Source map

- [queries.py](queries.py): historical baseline and current-day selection.
- [monitors.py](monitors.py): classification.
- [db.py](db.py): PostgreSQL connection.
- [main.py](main.py): alert formatting and dispatch.
- [config.py](config.py): environment-specific configuration; do not commit real credentials.

## Setup and current limitations

Install psycopg2-binary in an isolated Python environment. Provide an authorized test database with refresh_history fields matching queries.py. Configure credentials securely. The email_service module imported by main.py is absent, so the full entrypoint cannot currently run as committed. Implement an approved email adapter before scheduling python main.py.

## Operational review

Null end times can prevent runtime comparison or cause an exception; active jobs are not reliably evaluated. Jobs without a historical baseline cannot be classified as slow. Add minimum sample counts, timezone handling, connection cleanup on errors, alert deduplication and secure configuration.

Validate with synthetic successful, failed, warning, slow, unfinished and baseline-free jobs. Verify that healthy runs do not send alerts. No database or email delivery tests were executed during this documentation review.
