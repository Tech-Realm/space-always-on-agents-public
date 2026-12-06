#!/usr/bin/env python3
"""Run a command under an exclusive lock with a timeout and a JSON-lines run log.
usage: run_once.py LOCKFILE LOGFILE TIMEOUT -- cmd args..."""
import fcntl, json, subprocess, sys, time
lock, log, timeout = sys.argv[1], sys.argv[2], int(sys.argv[3]); cmd = sys.argv[sys.argv.index("--") + 1:]
fh = open(lock, "w")
try:
    fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    print("already running"); sys.exit(0)
t0 = time.time()
try:
    rc = subprocess.run(cmd, timeout=timeout).returncode
except subprocess.TimeoutExpired:
    rc = 124
open(log, "a").write(json.dumps({"start": t0, "secs": round(time.time() - t0, 1), "rc": rc, "cmd": cmd[0]}) + "\n")
sys.exit(rc)
