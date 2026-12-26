import asyncio
from time import perf_counter
from urllib.parse import quote
import httpx

async def lookup(client, name):
    try:
        response = await client.get('/nutrition/' + quote(name, safe=''))
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        return {'ingredient': name, 'error': 'timeout'}
    except httpx.HTTPError:
        return {'ingredient': name, 'error': 'upstream failure'}

async def batch(names, timeout=3):
    async with httpx.AsyncClient(base_url='http://127.0.0.1:5001', timeout=timeout) as client:
        return await asyncio.gather(*(lookup(client, name) for name in names))

async def main():
    names = ['eggs','tomatoes','peppers','onion','cumin']
    for n, timeout in [(1,3),(3,3),(5,3),(3,0.1)]:
        start = perf_counter()
        rows = await batch(names[:n], timeout)
        print(n, timeout, round(perf_counter()-start,3), [r.get('error',r['ingredient']) for r in rows])

if __name__ == '__main__':
    asyncio.run(main())
