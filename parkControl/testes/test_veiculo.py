from datetime import datetime, timedelta
import unittest

from src.models.carro import Carro
from src.models.moto import Moto
from src.models.veiculo import Veiculo


class TestVeiculo(unittest.TestCase):
    def setUp(self) -> None:
        self.entrada = datetime(2026, 1, 1, 10, 0)

    def test_veiculo_abstrato_nao_pode_ser_instanciado(self) -> None:
        with self.assertRaises(TypeError):
            Veiculo("ABC1234", self.entrada, 1, 8.0)

    def test_calculo_polinorfico_usa_tarifa_da_subclasse(self) -> None:
        saida = self.entrada + timedelta(hours=1, seconds=1)
        carro = Carro("ABC1234", self.entrada, 1)
        moto = Moto("DEF1G23", self.entrada, 2)

        self.assertEqual(carro.calcular_valor(saida), 16.0)
        self.assertEqual(moto.calcular_valor(saida), 10.0)

    def test_cobra_minimo_de_uma_hora(self) -> None:
        carro = Carro("ABC1234", self.entrada, 1)
        self.assertEqual(
            carro.calcular_valor(self.entrada + timedelta(minutes=5)), 8.0
        )

    def test_rejeita_placa_invalida_tarifa_e_horario_anterior(self) -> None:
        with self.assertRaises(ValueError):
            Carro("placa", self.entrada, 1)
        with self.assertRaises(ValueError):
            Carro("ABC1234", self.entrada, 1, 0)
        with self.assertRaises(ValueError):
            Carro("AB C1234", self.entrada, 1)
        with self.assertRaises(ValueError):
            Carro("ABC1234", self.entrada, 21)
        carro = Carro("ABC1234", self.entrada, 1)
        with self.assertRaises(ValueError):
            carro.calcular_valor(self.entrada - timedelta(seconds=1))
        with self.assertRaises(ValueError):
            carro.horario_entrada = "01/01/2026"


if __name__ == "__main__":
    unittest.main()
