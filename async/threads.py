from concurrent.futures import ThreadPoolExecutor
from time import perf_counter
import httpx

names = ['eggs', 'tomatoes', 'peppers']
with httpx.Client(base_url='http://127.0.0.1:5001', timeout=4) as client:
    def fetch(name):
        r = client.get('/nutrition/' + name)
        r.raise_for_status()
        return r.json()['ingredient']
    for threaded in (False, True):
        start = perf_counter()
        if threaded:
            with ThreadPoolExecutor(max_workers=3) as pool:
                results = list(pool.map(fetch, names))
        else:
            results = [fetch(n) for n in names]
        end = perf_counter()
        print(results, 'start', start, 'end', end, 'elapsed', end-start)
