from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass(frozen=True)
class Registro:
    id: int
    placa: str
    tipo: str
    horario_entrada: datetime
    horario_saida: datetime | None
    vaga: int
    duracao_segundos: int | None
    valor: float | None
    placa_saida: str | None = None

    @property
    def tempo_permanencia(self) -> timedelta | None:
        if self.duracao_segundos is not None:
            return timedelta(seconds=self.duracao_segundos)
        if self.horario_saida is not None:
            return self.horario_saida - self.horario_entrada
        return None
