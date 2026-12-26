from flask import Flask, jsonify
from async_lookup import batch

app = Flask(__name__)
recipes = {1: ['eggs', 'tomatoes', 'peppers', 'onion', 'cumin']}

@app.get('/recipes/<int:recipe_id>/nutrition')
async def nutrition(recipe_id):
    names = recipes.get(recipe_id)
    if names is None:
        return jsonify(error='Recipe not found'), 404
    rows = await batch(names, timeout=2)
    return jsonify(recipe_id=recipe_id, ingredients=rows,
                   partial=any('error' in row for row in rows))

import asyncio
import httpx

FOODS = ('milk', 'yogurt', 'honey')
app.config.update(DEADLINE=2, CALL_LIMIT=1.5, SERVICE='http://127.0.0.1:5001')

def fallback(name):
    return dict(ingredient=name, calories=None, status='fallback')

async def calories(client, name):
    try:
        response = await asyncio.wait_for(client.get('/nutrition/' + name), app.config['CALL_LIMIT'])
        response.raise_for_status()
        value = response.json()['calories']
        if type(value) not in (int, float) or value < 0:
            return fallback(name)
        return dict(ingredient=name, calories=value, status='ok')
    except (asyncio.TimeoutError, httpx.HTTPError, KeyError, TypeError, ValueError):
        return fallback(name)

async def compare(serial=False):
    async with httpx.AsyncClient(base_url=app.config['SERVICE'], trust_env=False, timeout=app.config['CALL_LIMIT']) as client:
        if serial:
            return [await calories(client, name) for name in FOODS]
        return await asyncio.gather(*(calories(client, name) for name in FOODS))

@app.get('/breakfast')
async def breakfast():
    try:
        rows = await asyncio.wait_for(compare(), app.config['DEADLINE'])
    except asyncio.TimeoutError:
        rows = [fallback(name) for name in FOODS]
    status = 'ok' if all(row['status']=='ok' for row in rows) else 'fallback'
    return jsonify(status=status, per='100 g', items=rows)
