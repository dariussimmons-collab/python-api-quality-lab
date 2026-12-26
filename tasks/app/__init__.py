import os
from dotenv import load_dotenv
from .config import configs
from flask import Flask

def create_app(config_name="development"):
    load_dotenv()
    app = Flask(__name__)
    app.config.from_object(configs[config_name])
    app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["TEST_DATABASE_URL" if app.testing else "DATABASE_URL"]
    if not app.config["SECRET_KEY"]:
        raise ValueError("SECRET_KEY is required")

    from .extensions import db, migrate
    from .tasks import bp
    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(bp)
    @app.get('/health')
    def health():
        return dict(status="ok", env=app.config["ENV_NAME"], testing=app.testing)

    return app
