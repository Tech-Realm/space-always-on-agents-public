# Evidence: cron-and-queues

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check cron-and-queues`.

## Checks

```yaml
checks:
  - name: lock-prevents-overlap
    run: "d=$(mktemp -d); python3 code/run_once.py $d/l $d/log 10 -- sleep 2 & sleep 0.5; python3 code/run_once.py $d/l $d/log 10 -- true; wait; wc -l < $d/log"
    expect_exit: 0
    expect_stdout: "already running"
    timeout: 20
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:41 | self-hosted | default | darwin-a8f040c2 | PASS | 2.16 |
| 2026-12-04T17:56:04 | self-hosted | default | darwin-a8f040c2 | PASS | 2.36 |
| 2026-12-04T17:56:06 | self-hosted | default | darwin-a8f040c2 | PASS | 2.36 |
| 2026-12-04T17:56:09 | self-hosted | default | darwin-a8f040c2 | PASS | 2.56 |
| 2026-12-04T18:07:55 | self-hosted | default | darwin-a8f040c2 | PASS | 2.44 |
| 2026-12-04T18:07:57 | self-hosted | default | darwin-a8f040c2 | PASS | 2.16 |
| 2026-12-04T18:07:59 | self-hosted | default | darwin-a8f040c2 | PASS | 2.53 |

