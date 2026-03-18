import logging
import os

from flask import Flask

from app.errors import register_error_handlers
from app.models import db
from app.routes import main_blueprint


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def create_app() -> Flask:
    configure_logging()

    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key")
    app.config["APP_NAME"] = "Python Pro Task Manager"
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL", "sqlite:///tasks.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    app.register_blueprint(main_blueprint)
    register_error_handlers(app)

    with app.app_context():
        db.create_all()
        app.logger.info("Banco de dados inicializado.")

    app.logger.info("Aplicacao Flask inicializada com sucesso.")
    return app