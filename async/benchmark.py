from recipe_api import app, compare, asyncio
from time import perf_counter
from statistics import mean
import json

def measure(fn):
    times = []
    for _ in range(3):
        t = perf_counter()
        result = fn()
        times.append(perf_counter()-t)
    print(', '.join(f'{x:.3f}' for x in times), f'seconds (min {min(times):.3f}, mean {mean(times):.3f})')
    return result

print('# Breakfast timings\n\nLocal slow-service on port 5001, one second per lookup. HTTPX uses a 1.5 second limit per call. The Flask route has a two second batch deadline.\n\nSequential calls, no batch deadline\n')
baseline = measure(lambda: asyncio.run(compare(serial=True)))
with app.test_client() as client:
    print('\nConcurrent Flask test client requests\n')
    response = measure(lambda: client.get('/breakfast'))
    print('\nHTTP',response.status_code,'\n\n    '+json.dumps(response.json))
    assert response.json['status']=='ok' and baseline == response.json['items']
    app.config['SERVICE'] = 'http://127.0.0.1:1'
    print('\nUnavailable service simulated with a closed local port\n')
    response = measure(lambda: client.get('/breakfast'))
    print('\nHTTP',response.status_code,'\n\n    '+json.dumps(response.json))
    assert response.json['status']=='fallback'
    print('\nAsync lets all three independent requests wait together. Sequential calls stack those waits. Threads can overlap them too, but an async client already fits this view without a separate thread pool.')
