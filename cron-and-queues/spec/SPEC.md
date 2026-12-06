# cron-and-queues

## Goal

Recurring jobs (scrapes, syncs, reports) run on schedule, never overlap, survive reboots, record each run, and are safe to re-run.

## Steps

1. Prefer systemd timers (Persistent=true catches missed runs) or launchd StartInterval on the Mac; cron only where nothing else exists.
2. Wrap the job with a lock: `flock -n /run/lock/job.lock job.sh` (Linux) or the Python lock in code/run_once.py (portable).
3. Make the job idempotent: keep a state file of processed ids; write output atomically (tmp + rename).
4. Log each run (start, end, result) to a JSON-lines file; a watchdog alerts if the last success is too old.
5. For bursts of work, a simple SQLite queue table (status, attempts, next_run_at) beats an external queue SaaS.

## Edge cases

- Two schedulers (cron + timer) for the same job = duplicate runs.

## Don'ts

- Don't let a job run forever: always set a timeout.
- Never put a password, token or key value in this pack: use the env NAMES in pack.yaml and `lp key add NAME`.
