import asyncio
import time

async def job(name, delay, blocking=False):
    print('start', name)
    if blocking:
        time.sleep(delay)
    else:
        await asyncio.sleep(delay)
    print('finish', name)
    return name

async def main():
    for mode in ('sequential','blocking','gather','tasks'):
        start = time.perf_counter()
        jobs = [job(name, delay, mode == 'blocking') for name, delay in [('A',1),('B',.5),('C',.25)]]
        if mode == 'sequential':
            results = [await j for j in jobs]
        elif mode == 'tasks':
            tasks = [asyncio.create_task(j) for j in jobs]
            results = [await t for t in tasks]
        else:
            results = await asyncio.gather(*jobs)
        print(mode, results, round(time.perf_counter()-start,3))

asyncio.run(main())
