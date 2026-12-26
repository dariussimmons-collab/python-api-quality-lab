from time import perf_counter
import requests

ingredients = ['eggs', 'tomatoes', 'peppers', 'onion', 'cumin']
for n in (1, 3, 5):
    start = perf_counter()
    for name in ingredients[:n]:
        response = requests.get(f'http://127.0.0.1:5001/nutrition/{name}', timeout=5)
        response.raise_for_status()
        assert response.json()['ingredient'] == name
    print(n, round(perf_counter() - start, 3))
