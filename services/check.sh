#!/bin/bash
set -eu
cd "$(dirname "$0")"
export INTERNAL_SERVICE_TOKEN=$(openssl rand -hex 32)
export JWT_SECRET=$(openssl rand -hex 32)
python3 recipes.py > /dev/null 2>&1 &
pid=$!
trap 'kill "$pid"' EXIT
sleep 1
kill -0 "$pid"
jwt=$(python3 -c 'import jwt,os,time;print(jwt.encode(dict(sub="1",iss="users",aud="recipes",exp=int(time.time())+300),os.environ["JWT_SECRET"],algorithm="HS256"))')
check(){
  expected=$1
  shift
  result=$(curl -si "$@" http://127.0.0.1:5002/recipes)
  echo "$result" | sed -n '1p;$p'
  [[ "$result" == "HTTP/1.1 $expected "* ]]
}
auth="Authorization: Bearer $jwt"
svc="X-Internal-Service-Token: $INTERNAL_SERVICE_TOKEN"
check 401
check 401 -H "$auth"
check 401 -H "$svc"
check 401 -H "$svc" -H 'Authorization: Bearer not.a.real.token'
check 401 -H "$auth" -H 'X-Internal-Service-Token: wrong'
check 200 -H "$auth" -H "$svc"
