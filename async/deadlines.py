import asyncio
import httpx
from async_lookup import lookup

async def limited(client, name, seconds):
    try:
        return await asyncio.wait_for(lookup(client, name), timeout=seconds)
    except asyncio.TimeoutError:
        return {'ingredient': name, 'error': 'deadline exceeded'}

async def main():
    async with httpx.AsyncClient(trust_env=False, base_url='http://127.0.0.1:5001', timeout=3) as client:
        rows = await asyncio.gather(limited(client,'eggs',2), limited(client,'onion',.1))
        print([(r['ingredient'],r.get('error','ok')) for r in rows])

if __name__ == '__main__':
    asyncio.run(main())
