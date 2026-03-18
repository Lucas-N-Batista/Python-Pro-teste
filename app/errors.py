import logging

from flask import Flask, render_template


logger = logging.getLogger(__name__)


def register_error_handlers(app: Flask) -> None:
    @app.errorhandler(404)
    def not_found(error):
        logger.warning("Rota nao encontrada: %s", error)
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def internal_error(error):
        logger.exception("Erro interno na aplicacao: %s", error)
        return render_template("500.html"), 500