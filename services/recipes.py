import jwt
import os, hmac
from flask import Flask, jsonify, request
app = Flask(__name__)

@app.get('/health')
def health():
    return jsonify(status='ok', service='recipes')

@app.get('/recipes')
def recipes():
    expected = os.environ["INTERNAL_SERVICE_TOKEN"]
    supplied = request.headers.get("X-Internal-Service-Token", "")
    if not expected or not hmac.compare_digest(expected.encode(), supplied.encode()):
        return jsonify(error="unauthorized"), 401
    scheme, _, token = request.headers.get("Authorization", "").partition(" ")
    if scheme.lower() != "bearer":
        return jsonify(error="unauthorized"), 401
    try:
        claims = jwt.decode(token, os.environ["JWT_SECRET"], algorithms=["HS256"],
                            issuer="users", audience="recipes", options={"require": ["exp", "sub"]})
        owner_id = claims["sub"]
        if not owner_id:
            return jsonify(error="unauthorized"), 401
    except jwt.InvalidTokenError:
        return jsonify(error="unauthorized"), 401
    return jsonify([])

if __name__ == '__main__':
    app.run(port=5002)
