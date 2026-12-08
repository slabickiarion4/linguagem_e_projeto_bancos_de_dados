from datetime import datetime, timedelta
import sqlite3

from flask import Blueprint, current_app, jsonify, request
from werkzeug.exceptions import BadRequest, UnsupportedMediaType

from src.models.veiculo import Veiculo
from src.services.estacionamento import Estacionamento


api = Blueprint("api", __name__, url_prefix="/api")


def _estacionamento() -> Estacionamento:
    return current_app.extensions["parkcontrol.estacionamento"]


def _json_body() -> dict:
    try:
        dados = request.get_json()
    except (BadRequest, UnsupportedMediaType) as erro:
        raise ValueError("O corpo da requisicao deve conter JSON valido.") from erro
    if not isinstance(dados, dict):
        raise ValueError("O corpo da requisicao deve ser um objeto JSON.")
    return dados


def _formatar_veiculo(veiculo: Veiculo) -> dict[str, object]:
    return {
        "placa": veiculo.placa,
        "tipo": veiculo.tipo,
        "vaga": veiculo.vaga,
        "horario_entrada": veiculo.horario_entrada.isoformat(),
    }


def _formatar_registro(registro) -> dict[str, object]:
    return {
        "id": registro.id,
        "placa": registro.placa,
        "placa_saida": registro.placa_saida,
        "tipo": registro.tipo,
        "vaga": registro.vaga,
        "horario_entrada": registro.horario_entrada.isoformat(),
        "horario_saida": (
            registro.horario_saida.isoformat() if registro.horario_saida else None
        ),
        "duracao_segundos": (
            int(registro.tempo_permanencia.total_seconds())
            if registro.tempo_permanencia is not None
            else None
        ),
        "valor": registro.valor,
    }


@api.get("/dashboard")
def dashboard():
    estacionamento = _estacionamento()
    relatorio = estacionamento.relatorio_financeiro()
    return jsonify(
        {
            "capacidade": estacionamento.capacidade,
            "vagas_ocupadas": relatorio["vagas_ocupadas"],
            "vagas_disponiveis": relatorio["vagas_disponiveis"],
            "carros_estacionados": sum(
                v.tipo == "carro" for v in estacionamento.consultar_veiculos()
            ),
            "motos_estacionadas": sum(
                v.tipo == "moto" for v in estacionamento.consultar_veiculos()
            ),
            "faturamento_dia": relatorio["faturamento_dia"],
            "taxa_ocupacao": relatorio["taxa_ocupacao"],
        }
    )


@api.get("/vagas")
def vagas():
    estacionamento = _estacionamento()
    veiculos = {
        veiculo.vaga: veiculo
        for veiculo in estacionamento.consultar_veiculos()
    }
    return jsonify(
        [
            {
                "numero": vaga.numero,
                "ocupada": vaga.ocupada,
                "veiculo": (
                    _formatar_veiculo(veiculos[vaga.numero])
                    if vaga.numero in veiculos
                    else None
                ),
            }
            for vaga in estacionamento.consultar_vagas()
        ]
    )


@api.get("/veiculos")
def veiculos():
    estacionamento = _estacionamento()
    pesquisa = request.args.get("placa", "").strip()
    if pesquisa:
        placa = Veiculo.validar_placa(pesquisa)
        veiculo = estacionamento.buscar_veiculo(placa)
        return jsonify([_formatar_veiculo(veiculo)] if veiculo else [])
    return jsonify(
        [
            _formatar_veiculo(veiculo)
            for veiculo in estacionamento.consultar_veiculos()
        ]
    )


@api.post("/entrada")
def entrada():
    dados = _json_body()
    if not isinstance(dados.get("placa"), str) or not isinstance(
        dados.get("tipo"), str
    ):
        raise ValueError("Informe placa e tipo de veiculo.")
    veiculo = _estacionamento().registrar_entrada(dados["placa"], dados["tipo"])
    return jsonify(
        {"mensagem": "Entrada registrada.", "veiculo": _formatar_veiculo(veiculo)}
    ), 201


@api.post("/saida/previa")
def previa_saida():
    dados = _json_body()
    if not isinstance(dados.get("placa"), str):
        raise ValueError("Informe a placa do veiculo.")
    previa = _estacionamento().previsualizar_saida(dados["placa"])
    return jsonify(
        {
            **previa,
            "horario_entrada": previa["horario_entrada"].isoformat(),
            "horario_saida": previa["horario_saida"].isoformat(),
            "tempo_permanencia": str(
                timedelta(seconds=int(previa["duracao_segundos"]))
            ),
        }
    )


@api.post("/saida")
def saida():
    dados = _json_body()
    if not isinstance(dados.get("placa"), str):
        raise ValueError("Informe a placa do veiculo.")
    registro = _estacionamento().registrar_saida(dados["placa"])
    return jsonify(
        {"mensagem": "Saida registrada e vaga liberada.", "registro": _formatar_registro(registro)}
    )


@api.put("/veiculos/placa")
def alterar_placa():
    dados = _json_body()
    atual, nova = dados.get("placa_atual"), dados.get("placa_nova")
    if not isinstance(atual, str) or not isinstance(nova, str):
        raise ValueError("Informe placa_atual e placa_nova.")
    veiculo = _estacionamento().alterar_placa(atual, nova)
    return jsonify(
        {"mensagem": "Placa atualizada.", "veiculo": _formatar_veiculo(veiculo)}
    )


@api.get("/historico")
def historico():
    registros = _estacionamento().consultar_historico()
    return jsonify([_formatar_registro(registro) for registro in registros])


@api.get("/relatorio")
def relatorio():
    data = request.args.get("data")
    if data:
        try:
            data = datetime.strptime(data, "%Y-%m-%d").date().isoformat()
        except ValueError as erro:
            raise ValueError("A data deve estar no formato AAAA-MM-DD.") from erro
    return jsonify(_estacionamento().relatorio_financeiro(data))


@api.get("/configuracoes")
def configuracoes():
    return jsonify(_estacionamento().consultar_tarifas())


@api.put("/configuracoes")
def salvar_configuracoes():
    dados = _json_body()
    estacionamento = _estacionamento()
    estacionamento.configurar_tarifas(dados.get("carro"), dados.get("moto"))
    return jsonify(
        {
            "mensagem": "Tarifas atualizadas.",
            "tarifas": estacionamento.consultar_tarifas(),
        }
    )


@api.errorhandler(ValueError)
def erro_validacao(erro: ValueError):
    return jsonify({"erro": str(erro)}), 400


@api.errorhandler(sqlite3.Error)
def erro_banco(erro: sqlite3.Error):
    current_app.logger.exception("Falha na persistencia SQLite")
    return jsonify({"erro": "Nao foi possivel concluir a operacao no banco de dados."}), 500
