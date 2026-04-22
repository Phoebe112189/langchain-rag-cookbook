#!/usr/bin/env bash
set -u
IMAGE="624734879556.dkr.ecr.ap-southeast-1.amazonaws.com/your-evaluation-image:latest"
LOG_TS() { date '+%Y-%m-%d %H:%M:%S'; }

aws ecr get-login-password --region ap-southeast-1 | docker login --username AWS --password-stdin 624734879556.dkr.ecr.ap-southeast-1.amazonaws.com || exit 1

attempt=1
while true; do
  echo "[$(LOG_TS)] === PUSH ATTEMPT ${attempt} ==="
  python3 - <<'PY'
import subprocess,sys
cmd=['docker','push','624734879556.dkr.ecr.ap-southeast-1.amazonaws.com/your-evaluation-image:latest']
try:
    p=subprocess.run(cmd, capture_output=True, text=True, timeout=420)
    out=(p.stdout or '')+(p.stderr or '')
    lines=out.splitlines()
    if lines:
        print('\n'.join(lines[-120:]))
    print(f'__RC__={p.returncode}')
    sys.exit(p.returncode)
except subprocess.TimeoutExpired as e:
    out=((e.stdout or '') if isinstance(e.stdout,str) else '')+((e.stderr or '') if isinstance(e.stderr,str) else '')
    lines=out.splitlines()
    if lines:
        print('\n'.join(lines[-80:]))
    print('__RC__=124')
    sys.exit(124)
PY
  rc=$?
  if [ "$rc" -eq 0 ]; then
    echo "[$(LOG_TS)] PUSH_SUCCEEDED on attempt ${attempt}"
    exit 0
  fi
  echo "[$(LOG_TS)] PUSH_FAILED rc=${rc}; retry in 20s"
  sleep 20
  attempt=$((attempt+1))
done
