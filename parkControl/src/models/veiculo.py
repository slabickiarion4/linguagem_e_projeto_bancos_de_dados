from abc import ABC, abstractmethod
from datetime import datetime
from math import ceil
import re

from src.config.configuracoes import CAPACIDADE_ESTACIONAMENTO, validar_tarifa


class Veiculo(ABC):
    """Dados e regras compartilhados por todos os veiculos estacionados."""

    _PADRAO_PLACA = re.compile(r"^[A-Z]{3}[0-9][A-Z0-9][0-9]{2}$")

    def __init__(
        self,
        placa: str,
        horario_entrada: datetime,
        vaga: int,
        tarifa_hora: float,
    ) -> None:
        self._placa = ""
        self.horario_entrada = horario_entrada
        self.vaga = vaga
        self.tarifa_hora = tarifa_hora
        self.placa = placa

    @staticmethod
    def validar_placa(placa: str) -> str:
        if not isinstance(placa, str):
            raise ValueError("A placa deve ser informada como texto.")
        normalizada = placa.strip().upper()
        if len(normalizada) == 8 and normalizada[3] == "-":
            normalizada = normalizada[:3] + normalizada[4:]
        if not Veiculo._PADRAO_PLACA.fullmatch(normalizada):
            raise ValueError(
                "Placa invalida. Use o formato ABC1234 ou ABC1D23."
            )
        return normalizada

    @property
    def placa(self) -> str:
        return self._placa

    @placa.setter
    def placa(self, valor: str) -> None:
        self._placa = self.validar_placa(valor)

    @property
    def horario_entrada(self) -> datetime:
        return self._horario_entrada

    @horario_entrada.setter
    def horario_entrada(self, valor: datetime) -> None:
        if not isinstance(valor, datetime):
            raise ValueError("O horario de entrada deve ser uma data e hora.")
        self._horario_entrada = valor

    @property
    def vaga(self) -> int:
        return self._vaga

    @vaga.setter
    def vaga(self, valor: int) -> None:
        if (
            isinstance(valor, bool)
            or not isinstance(valor, int)
            or not 1 <= valor <= CAPACIDADE_ESTACIONAMENTO
        ):
            raise ValueError(
                f"A vaga deve ser um numero entre 1 e "
                f"{CAPACIDADE_ESTACIONAMENTO}."
            )
        self._vaga = valor

    @property
    def tarifa_hora(self) -> float:
        return self._tarifa_hora

    @tarifa_hora.setter
    def tarifa_hora(self, valor: float) -> None:
        self._tarifa_hora = validar_tarifa(valor)

    @property
    @abstractmethod
    def tipo(self) -> str:
        """Retorna o tipo concreto de veiculo."""

    @abstractmethod
    def calcular_valor(
        self, horario_saida: datetime, tarifa_hora: float | None = None
    ) -> float:
        """Calcula a cobranca por hora iniciada, com minimo de uma hora."""
        if not isinstance(horario_saida, datetime):
            raise ValueError("O horario de saida deve ser uma data e hora.")
        if horario_saida < self.horario_entrada:
            raise ValueError("O horario de saida nao pode anteceder a entrada.")
        tarifa = self.tarifa_hora if tarifa_hora is None else validar_tarifa(tarifa_hora)
        segundos = (horario_saida - self.horario_entrada).total_seconds()
        horas_cobradas = max(1, ceil(segundos / 3600))
        return round(horas_cobradas * tarifa, 2)
