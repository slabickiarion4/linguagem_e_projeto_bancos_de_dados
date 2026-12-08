from datetime import datetime

from src.config.configuracoes import TARIFAS_PADRAO
from src.models.veiculo import Veiculo


class Carro(Veiculo):
    def __init__(
        self,
        placa: str,
        horario_entrada: datetime,
        vaga: int,
        tarifa_hora: float = TARIFAS_PADRAO["carro"],
    ) -> None:
        super().__init__(placa, horario_entrada, vaga, tarifa_hora)

    @property
    def tipo(self) -> str:
        return "carro"

    def calcular_valor(
        self, horario_saida: datetime, tarifa_hora: float | None = None
    ) -> float:
        return super().calcular_valor(horario_saida, tarifa_hora)
