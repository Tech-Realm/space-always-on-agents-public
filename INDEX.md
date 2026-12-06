<!-- lp:generated:start -->
# Always-on agents (public packs): pack index

Space `always-on-agents-public` · category self-hosting-infra · visibility public-approved · owner waleed

## self-hosting-infra

### cron-and-queues 1.0.0

Scheduled jobs that don't overlap or vanish: cron/systemd timers with locks, idempotent state, run logs

Goal: Recurring jobs (scrapes, syncs, reports) run on schedule, never overlap, survive reboots, record each run, and are safe to re-run.

- path: `cron-and-queues/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via self-hosted · reliability 7/7
<!-- lp:generated:end -->
