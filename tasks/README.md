# Tasks API

From this folder, using a fresh virtual environment, run

```sh
python3 -m pip install -r requirements.txt
sed "s/^SECRET_KEY=.*/SECRET_KEY=$(openssl rand -hex 32)/" .env.example > .env
python3 -m flask --app app db upgrade
python3 -m flask --app app run --port 5050
```

In another terminal, create a task and check that it was saved.

```sh
curl -i -H 'Content-Type: application/json' -d '{"title":"Wash driveway"}' http://127.0.0.1:5050/tasks
curl -i http://127.0.0.1:5050/tasks
```

This local exercise has no authentication. Keep it on localhost. The development database is created under instance/. The test configuration uses a separate in-memory database.
