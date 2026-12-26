import os
from flask import Flask, jsonify, request
app = Flask(__name__)
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
limiter = Limiter(get_remote_address, app=app, storage_uri="memory://", headers_enabled=True)
@app.errorhandler(429)
def throttled(error):
    return jsonify(error="rate limit exceeded"), 429

@app.get('/health')
def health():
    return jsonify(service='gateway', status='ok')

import httpx
USERS = 'http://127.0.0.1:5001'
RECIPES = 'http://127.0.0.1:5002'

@app.post('/login')
@limiter.limit("10 per minute")
async def login():
    async with httpx.AsyncClient(trust_env=False) as client:
        r = await client.post(USERS + '/login', json=request.get_json())
    return jsonify(r.json()), r.status_code

import asyncio

@app.get('/me')
async def me():
    headers = {'Authorization': request.headers.get('Authorization', ''),
               'X-Internal-Service-Token': os.environ['INTERNAL_SERVICE_TOKEN']}
    async def fetch(client, url):
        try:
            r = await asyncio.wait_for(client.get(url, headers=headers, timeout=2), 2)
            if r.status_code in (401, 403):
                raise PermissionError(r.status_code)
            r.raise_for_status()
            return r.json()
        except (httpx.HTTPError, asyncio.TimeoutError, ValueError):
            return None

    async with httpx.AsyncClient(trust_env=False) as client:
        results = await asyncio.gather(fetch(client, USERS + '/me'),
                                       fetch(client, RECIPES + '/recipes'), return_exceptions=True)
    for result in results:
        if isinstance(result, PermissionError):
            return jsonify(error='access denied'), result.args[0]
        if isinstance(result, Exception):
            raise result
    data = dict(zip(('user', 'recipes'), results))
    missing = [key for key, value in data.items() if value is None]
    if len(missing) == 2:
        return jsonify(error='services unavailable', missing=missing), 503
    return jsonify(**data, missing=missing, completeness='partial' if missing else 'full')

if __name__ == '__main__':
    app.run(port=int(os.getenv('GATEWAY_PORT', '5003')))
