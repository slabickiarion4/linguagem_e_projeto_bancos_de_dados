from src.config.configuracoes import CAPACIDADE_ESTACIONAMENTO
from src.models.veiculo import Veiculo


class Vaga:
    def __init__(self, numero: int) -> None:
        if (
            isinstance(numero, bool)
            or not isinstance(numero, int)
            or not 1 <= numero <= CAPACIDADE_ESTACIONAMENTO
        ):
            raise ValueError(
                f"A vaga deve ser um numero entre 1 e "
                f"{CAPACIDADE_ESTACIONAMENTO}."
            )
        self._numero = numero
        self._veiculo: Veiculo | None = None

    @property
    def numero(self) -> int:
        return self._numero

    @property
    def ocupada(self) -> bool:
        return self._veiculo is not None

    @property
    def veiculo(self) -> Veiculo | None:
        return self._veiculo

    def disponivel(self) -> bool:
        return not self.ocupada

    def ocupar(self, veiculo: Veiculo) -> None:
        if not isinstance(veiculo, Veiculo):
            raise TypeError("A vaga so pode ser ocupada por um Veiculo.")
        if self.ocupada:
            raise ValueError(f"A vaga {self.numero} ja esta ocupada.")
        if veiculo.vaga != self.numero:
            raise ValueError("A vaga e o veiculo informam numeros diferentes.")
        self._veiculo = veiculo

    def liberar(self) -> Veiculo:
        if self._veiculo is None:
            raise ValueError(f"A vaga {self.numero} ja esta disponivel.")
        veiculo = self._veiculo
        self._veiculo = None
        return veiculo
