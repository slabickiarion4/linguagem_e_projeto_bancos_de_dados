from datetime import datetime, timedelta
from pathlib import Path
import tempfile
import unittest

from src.database.banco import BancoDados
from src.services.estacionamento import Estacionamento


class TestEstacionamento(unittest.TestCase):
    def setUp(self) -> None:
        self.diretorio = tempfile.TemporaryDirectory()
        self.caminho_banco = Path(self.diretorio.name) / "teste.db"
        self.estacionamento = Estacionamento(BancoDados(self.caminho_banco))
        self.entrada = datetime(2026, 1, 1, 10, 0)

    def tearDown(self) -> None:
        self.diretorio.cleanup()

    def test_entrada_de_carro_ocupa_vaga(self) -> None:
        veiculo = self.estacionamento.registrar_entrada(
            "ABC1234", "carro", self.entrada
        )
        self.assertEqual(veiculo.vaga, 1)
        self.assertTrue(self.estacionamento.consultar_vagas()[0].ocupada)

    def test_entrada_de_moto_ocupa_vaga(self) -> None:
        veiculo = self.estacionamento.registrar_entrada(
            "DEF1G23", "moto", self.entrada
        )
        self.assertEqual(veiculo.tipo, "moto")
        self.assertTrue(self.estacionamento.consultar_vagas()[0].ocupada)

    def test_recusa_entrada_quando_20_vagas_estao_ocupadas(self) -> None:
        for numero in range(20):
            placa = f"ABC{numero:04d}"
            self.estacionamento.registrar_entrada(placa, "carro", self.entrada)
        with self.assertRaisesRegex(ValueError, "Nao ha vagas"):
            self.estacionamento.registrar_entrada(
                "XYZ9999", "moto", self.entrada
            )
        self.assertEqual(len(self.estacionamento.consultar_veiculos()), 20)

    def test_recusa_placa_duplicada(self) -> None:
        self.estacionamento.registrar_entrada(
            "ABC1234", "carro", self.entrada
        )
        with self.assertRaisesRegex(ValueError, "ja esta estacionada"):
            self.estacionamento.registrar_entrada(
                "ABC-1234", "moto", self.entrada
            )

    def test_saida_calcula_valor_e_libera_vaga(self) -> None:
        self.estacionamento.registrar_entrada(
            "ABC1234", "carro", self.entrada
        )
        relatorio_aberto = self.estacionamento.relatorio_financeiro()
        self.assertEqual(relatorio_aberto["total_veiculos"], 1)
        self.assertEqual(relatorio_aberto["vagas_ocupadas"], 1)
        self.assertEqual(relatorio_aberto["faturamento"], 0.0)
        registro = self.estacionamento.registrar_saida(
            "ABC1234", self.entrada + timedelta(hours=1, minutes=1)
        )
        self.assertEqual(registro.valor, 16.0)
        self.assertEqual(registro.vaga, 1)
        self.assertFalse(self.estacionamento.consultar_vagas()[0].ocupada)
        self.assertEqual(self.estacionamento.relatorio_financeiro()["faturamento"], 16.0)

    def test_placa_invalida_e_saida_de_veiculo_inexistente_sao_recusadas(self) -> None:
        with self.assertRaises(ValueError):
            self.estacionamento.registrar_entrada(
                "", "carro", self.entrada
            )
        with self.assertRaises(ValueError):
            self.estacionamento.registrar_entrada(
                "ABC1234", "bicicleta", self.entrada
            )
        with self.assertRaises(ValueError):
            self.estacionamento.registrar_saida("ABC1234", self.entrada)

    def test_alteracao_de_placa_preserva_entrada_no_historico(self) -> None:
        self.estacionamento.registrar_entrada(
            "ABC1234", "carro", self.entrada
        )
        self.estacionamento.alterar_placa("ABC1234", "XYZ9876")
        self.assertIsNone(self.estacionamento.buscar_veiculo("ABC1234"))
        saida = self.estacionamento.registrar_saida(
            "XYZ9876", self.entrada + timedelta(hours=1)
        )
        historico = self.estacionamento.consultar_historico()[0]
        self.assertEqual(saida.placa_saida, "XYZ9876")
        self.assertEqual(historico.placa, "ABC1234")
        self.assertEqual(historico.placa_saida, "XYZ9876")

    def test_persistencia_e_validacao_de_tarifas(self) -> None:
        self.estacionamento.registrar_entrada(
            "ABC1234", "carro", self.entrada
        )
        self.estacionamento.configurar_tarifas(9.5, 6.5)
        reiniciado = Estacionamento(BancoDados(self.caminho_banco))
        self.assertEqual(reiniciado.consultar_tarifas(), {"carro": 9.5, "moto": 6.5})
        self.assertEqual(reiniciado.buscar_veiculo("ABC1234").vaga, 1)
        registro = reiniciado.registrar_saida(
            "ABC1234", self.entrada + timedelta(hours=1)
        )
        self.assertEqual(registro.valor, 9.5)
        self.assertEqual(len(reiniciado.consultar_historico()), 1)
        with self.assertRaises(ValueError):
            reiniciado.configurar_tarifas(-1, 6.5)


if __name__ == "__main__":
    unittest.main()
