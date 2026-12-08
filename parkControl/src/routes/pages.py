from flask import Blueprint, render_template


pages = Blueprint("pages", __name__)


@pages.get("/")
def inicio():
    return render_template("dashboard.html", pagina="dashboard")


@pages.get("/<pagina>")
def exibir_pagina(pagina: str):
    paginas = {
        "dashboard",
        "vagas",
        "entrada",
        "saida",
        "veiculos",
        "historico",
        "financeiro",
        "configuracoes",
    }
    if pagina not in paginas:
        return render_template("dashboard.html", pagina="dashboard"), 404
    return render_template(f"{pagina}.html", pagina=pagina)
