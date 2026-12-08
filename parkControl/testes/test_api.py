from datetime import datetime
from pathlib import Path
import tempfile
import unittest

from src.app import create_app


class TestAplicacaoWeb(unittest.TestCase):
    def setUp(self) -> None:
        self.diretorio = tempfile.TemporaryDirectory()
        banco = Path(self.diretorio.name) / "web-test.db"
        self.app = create_app(banco)
        self.app.config.update(TESTING=True)
        self.cliente = self.app.test_client()

    def tearDown(self) -> None:
        self.diretorio.cleanup()

    def test_paginas_web_sao_renderizadas(self) -> None:
        for pagina in (
            "/",
            "/dashboard",
            "/vagas",
            "/entrada",
            "/saida",
            "/veiculos",
            "/historico",
            "/financeiro",
            "/configuracoes",
        ):
            with self.subTest(pagina=pagina):
                resposta = self.cliente.get(pagina)
                self.assertEqual(resposta.status_code, 200)
                self.assertIn(b"ParkControl", resposta.data)

    def test_dashboard_e_mapa_exibem_as_vinte_vagas(self) -> None:
        dashboard = self.cliente.get("/api/dashboard")
        vagas = self.cliente.get("/api/vagas")

        self.assertEqual(dashboard.status_code, 200)
        self.assertEqual(dashboard.json["capacidade"], 20)
        self.assertEqual(dashboard.json["vagas_disponiveis"], 20)
        self.assertEqual(len(vagas.json), 20)

    def test_entrada_duplicidade_validacao_e_saida_confirmada(self) -> None:
        entrada = self.cliente.post(
            "/api/entrada", json={"placa": "ABC1234", "tipo": "carro"}
        )
        self.assertEqual(entrada.status_code, 201)
        self.assertEqual(entrada.json["veiculo"]["vaga"], 1)

        duplicado = self.cliente.post(
            "/api/entrada", json={"placa": "ABC-1234", "tipo": "moto"}
        )
        invalido = self.cliente.post(
            "/api/entrada", json={"placa": "ruim", "tipo": "carro"}
        )
        self.assertEqual(duplicado.status_code, 400)
        self.assertEqual(invalido.status_code, 400)

        previa = self.cliente.post(
            "/api/saida/previa", json={"placa": "ABC1234"}
        )
        self.assertEqual(previa.status_code, 200)
        self.assertEqual(previa.json["valor"], 8.0)

        saida = self.cliente.post("/api/saida", json={"placa": "ABC1234"})
        self.assertEqual(saida.status_code, 200)
        self.assertEqual(saida.json["registro"]["valor"], 8.0)
        self.assertEqual(self.cliente.get("/api/vagas").json[0]["ocupada"], False)
        self.assertEqual(len(self.cliente.get("/api/historico").json), 1)

    def test_alteracao_de_placa_tarifas_e_relatorio(self) -> None:
        self.cliente.post(
            "/api/entrada", json={"placa": "DEF1G23", "tipo": "moto"}
        )
        alteracao = self.cliente.put(
            "/api/veiculos/placa",
            json={"placa_atual": "DEF1G23", "placa_nova": "XYZ9876"},
        )
        self.assertEqual(alteracao.status_code, 200)
        self.assertEqual(
            self.cliente.get("/api/veiculos?placa=XYZ9876").json[0]["placa"],
            "XYZ9876",
        )

        tarifas = self.cliente.put(
            "/api/configuracoes", json={"carro": 10.0, "moto": 6.0}
        )
        invalidas = self.cliente.put(
            "/api/configuracoes", json={"carro": 0, "moto": 6.0}
        )
        self.assertEqual(tarifas.status_code, 200)
        self.assertEqual(tarifas.json["tarifas"]["moto"], 6.0)
        self.assertEqual(invalidas.status_code, 400)

        saida = self.cliente.post("/api/saida", json={"placa": "XYZ9876"})
        self.assertEqual(saida.json["registro"]["valor"], 6.0)
        relatorio = self.cliente.get(
            f"/api/relatorio?data={datetime.now().date().isoformat()}"
        )
        self.assertEqual(relatorio.status_code, 200)
        self.assertEqual(relatorio.json["saidas_dia"], 1)
        self.assertEqual(relatorio.json["faturamento_dia"], 6.0)

    def test_erros_de_api_retorna_json_e_status_apropriado(self) -> None:
        sem_veiculo = self.cliente.post("/api/saida", json={"placa": "ABC1234"})
        rota_inexistente = self.cliente.get("/api/rota-inexistente")
        data_invalida = self.cliente.get("/api/relatorio?data=ontem")

        self.assertEqual(sem_veiculo.status_code, 400)
        self.assertIn("erro", sem_veiculo.json)
        self.assertEqual(rota_inexistente.status_code, 404)
        self.assertIn("erro", rota_inexistente.json)
        self.assertEqual(data_invalida.status_code, 400)


if __name__ == "__main__":
    unittest.main()
