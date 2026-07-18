from flask import Flask
from app.extensions import (db, migrate, jwt, bcrypt, cors)
from app.config import Config
from app.api.auth import auth_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    app.register_blueprint(auth_bp)

    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)
    jwt.init_app(app)
    cors.init_app(app, supports_credentials=True)

    return app