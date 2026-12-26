import hmac, os, time, jwt
from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
password_hash = generate_password_hash(os.environ['DEMO_PASSWORD'], method='pbkdf2:sha256')

@app.post('/login')
def login():
    data = request.get_json()
    if data.get('email') != 'demo@example.test' or not check_password_hash(password_hash, data.get('password','')):
        return jsonify(error='unauthorized'), 401
    return jsonify(access_token=jwt.encode(dict(sub='1', iss='users', aud='recipes',
        exp=int(time.time())+300), os.environ['JWT_SECRET'], algorithm='HS256'))

@app.get('/me')
def me():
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
    return jsonify(id=owner_id, email='demo@example.test')

if __name__ == '__main__':
    app.run(port=5001)
