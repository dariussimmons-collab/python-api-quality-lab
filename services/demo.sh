#!/bin/bash
set -eu
cd "$(dirname "$0")"
export DEMO_PASSWORD=$(openssl rand -hex 16)
export INTERNAL_SERVICE_TOKEN=$(openssl rand -hex 32)
export JWT_SECRET=$(openssl rand -hex 32)
pids=""
trap 'kill $pids 2>/dev/null || true' EXIT
for service in users recipes services/gateway/app; do
  python3 "$service.py" >&2 &
  if [ "$service" = recipes ]; then recipes_pid=$!; fi
  pids="$pids $!"
done
for i in {1..600}; do curl --max-time 12 -fsS http://127.0.0.1:5003/health 2>/dev/null && break; sleep 0.2; done; sleep 1
for pid in $pids; do kill -0 "$pid"; done
login=$(curl --max-time 12 -fsS -H 'Content-Type: application/json' -d "{\"email\":\"demo@example.test\",\"password\":\"$DEMO_PASSWORD\"}" http://127.0.0.1:5003/login)
JWT=$(echo "$login" | python3 -c 'import json,sys;print(json.load(sys.stdin)["access_token"])')
curl -si -H "Authorization: Bearer $JWT" -H "X-Internal-Service-Token: $INTERNAL_SERVICE_TOKEN" http://127.0.0.1:5002/recipes
curl --max-time 12 -fsS -H "Authorization: Bearer $JWT" http://127.0.0.1:5003/me
kill "$recipes_pid"
wait "$recipes_pid" || true
curl --max-time 12 -fsS -H "Authorization: Bearer $JWT" http://127.0.0.1:5003/me
