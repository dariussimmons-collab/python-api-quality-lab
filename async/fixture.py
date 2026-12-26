"""Local fixture for the three independent lookups in benchmark.py."""
from time import sleep
from flask import Flask

app = Flask(__name__)
VALUES = {'milk': 42, 'yogurt': 59, 'honey': 304}

@app.get('/nutrition/<name>')
def lookup(name):
    if name not in VALUES:
        return {'error': 'unknown sample'}, 404
    sleep(1)
    return {'ingredient': name, 'calories': VALUES[name]}

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001, threaded=True)
