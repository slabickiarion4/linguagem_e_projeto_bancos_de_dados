from pathlib import Path

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

from src.config.configuracoes import CAMINHO_BANCO
from src.database.banco import BancoDados
from src.routes.api import api
from src.routes.pages import pages
from src.services.estacionamento import Estacionamento


def create_app(database_path: str | Path | None = None) -> Flask:
    app = Flask(__name__, template_folder="templates", static_folder="static")
    banco = BancoDados(database_path or CAMINHO_BANCO)
    estacionamento = Estacionamento(banco)
    app.extensions["parkcontrol.estacionamento"] = estacionamento
    app.register_blueprint(pages)
    app.register_blueprint(api)

    @app.errorhandler(HTTPException)
    def erro_http(erro):
        if request.path.startswith("/api/"):
            return jsonify({"erro": erro.description}), erro.code
        return erro

    @app.errorhandler(500)
    def erro_interno(erro):
        app.logger.error(
            "Falha nao tratada na requisicao",
            exc_info=(type(erro), erro, erro.__traceback__),
        )
        if request.path.startswith("/api/"):
            return jsonify({"erro": "Ocorreu um erro interno no servidor."}), 500
        return erro

    return app


if __name__ == "__main__":
    create_app().run()
