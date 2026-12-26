import asyncio
import time

async def main():
    for blocking in (False, True):
        start = time.perf_counter()
        async def heartbeat():
            for _ in range(5):
                print(round(time.perf_counter() - start, 3))
                await asyncio.sleep(.2)
        async def worker():
            if blocking:
                time.sleep(1)
            else:
                await asyncio.sleep(1)
        await asyncio.gather(heartbeat(), worker())
        print('elapsed', time.perf_counter()-start)

asyncio.run(main())
