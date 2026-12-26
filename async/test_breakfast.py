from recipe_api import app, compare, asyncio
from time import perf_counter

start = perf_counter()
baseline = asyncio.run(compare(serial=True))
print('serial', perf_counter()-start, baseline)
with app.test_client() as client:
    for config in [{}, {'DEADLINE':0.1}, {'DEADLINE':2,'SERVICE':'http://127.0.0.1:5001/missing'}]:
        app.config.update(config)
        start = perf_counter()
        r = client.get('/breakfast')
        print(r.status_code, perf_counter()-start, r.json)
        assert r.status_code == 200
        if not config:
            assert r.json['items'] == baseline and r.json['status']=='ok'
        else:
            assert all(x['status']=='fallback' and x['calories'] is None for x in r.json['items'])
