from math import isfinite
import os
from pathlib import Path


CAPACIDADE_ESTACIONAMENTO = 20
TARIFAS_PADRAO = {"carro": 8.00, "moto": 5.00}
CAMINHO_BANCO = Path(
    os.environ.get(
        "PARKCONTROL_DB_PATH",
        str(Path(__file__).resolve().parents[2] / "parkcontrol.db"),
    )
)


def validar_tarifa(valor: float) -> float:
    """Valida e normaliza uma tarifa horaria."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError("A tarifa deve ser um numero.")
    tarifa = float(valor)
    if not isfinite(tarifa) or tarifa <= 0:
        raise ValueError("A tarifa deve ser maior que zero.")
    return tarifa
