from datetime import datetime
from threading import RLock
from typing import Iterable

from src.config.configuracoes import CAPACIDADE_ESTACIONAMENTO, validar_tarifa
from src.database.banco import BancoDados
from src.models.carro import Carro
from src.models.moto import Moto
from src.models.registro import Registro
from src.models.vaga import Vaga
from src.models.veiculo import Veiculo


TIPOS_VEICULO = {"carro": Carro, "moto": Moto}


def calcular_valores(
    veiculos: Iterable[Veiculo],
    horario_saida: datetime,
    tarifas: dict[str, float],
) -> list[float]:
    """Aplica polimorficamente a regra de cobranca de cada veiculo."""
    return [
        veiculo.calcular_valor(horario_saida, tarifas[veiculo.tipo])
        for veiculo in veiculos
    ]


class Estacionamento:
    def __init__(self, banco: BancoDados | None = None) -> None:
        self._banco = banco or BancoDados()
        self._lock = RLock()
        self._vagas: dict[int, Vaga] = {}
        self._veiculos: dict[str, Veiculo] = {}
        self._tarifas: dict[str, float] = {}
        self._carregar_estado()

    def _carregar_estado(self) -> None:
        tarifas = self._banco.obter_tarifas()
        vagas = {
            int(linha["numero"]): Vaga(int(linha["numero"]))
            for linha in self._banco.obter_vagas()
        }
        veiculos: dict[str, Veiculo] = {}
        for linha in self._banco.obter_veiculos_estacionados():
            tipo = str(linha["tipo"])
            classe = TIPOS_VEICULO[tipo]
            veiculo = classe(
                placa=str(linha["placa"]),
                horario_entrada=datetime.fromisoformat(
                    str(linha["horario_entrada"])
                ),
                vaga=int(linha["vaga"]),
                tarifa_hora=tarifas[tipo],
            )
            vagas[veiculo.vaga].ocupar(veiculo)
            veiculos[veiculo.placa] = veiculo
        self._vagas = vagas
        self._veiculos = veiculos
        self._tarifas = tarifas

    def registrar_entrada(
        self,
        placa: str,
        tipo: str,
        horario_entrada: datetime | None = None,
    ) -> Veiculo:
        tipo_normalizado = tipo.strip().lower() if isinstance(tipo, str) else ""
        if tipo_normalizado not in TIPOS_VEICULO:
            raise ValueError("Tipo inexistente. Informe carro ou moto.")
        classe = TIPOS_VEICULO[tipo_normalizado]
        momento = horario_entrada or datetime.now()
        with self._lock:
            self._carregar_estado()
            if self._veiculos.get(Veiculo.validar_placa(placa)):
                raise ValueError(f"A placa {placa} ja esta estacionada.")
            if not any(vaga.disponivel() for vaga in self._vagas.values()):
                raise ValueError("Nao ha vagas disponiveis.")
            veiculo = classe(placa, momento, 1, self._tarifas[tipo_normalizado])
            numero_vaga, _ = self._banco.registrar_entrada(
                veiculo.placa, tipo_normalizado, momento
            )
            veiculo.vaga = numero_vaga
            self._carregar_estado()
            return self._veiculos[veiculo.placa]

    def registrar_saida(
        self, placa: str, horario_saida: datetime | None = None
    ) -> Registro:
        placa_normalizada = Veiculo.validar_placa(placa)
        momento = horario_saida or datetime.now()
        with self._lock:
            self._carregar_estado()
            veiculo = self._veiculos.get(placa_normalizada)
            if veiculo is None:
                raise ValueError(
                    f"Nao ha veiculo estacionado com a placa {placa_normalizada}."
                )
            valor = calcular_valores([veiculo], momento, self._tarifas)[0]
            dados = self._banco.registrar_saida(
                placa_normalizada, momento, valor
            )
            self._carregar_estado()
        return Registro(**dados)

    def previsualizar_saida(
        self, placa: str, horario_saida: datetime | None = None
    ) -> dict[str, object]:
        placa_normalizada = Veiculo.validar_placa(placa)
        momento = horario_saida or datetime.now()
        with self._lock:
            self._carregar_estado()
            veiculo = self._veiculos.get(placa_normalizada)
            if veiculo is None:
                raise ValueError(
                    f"Nao ha veiculo estacionado com a placa {placa_normalizada}."
                )
            valor = calcular_valores([veiculo], momento, self._tarifas)[0]
            duracao = momento - veiculo.horario_entrada
            return {
                "placa": veiculo.placa,
                "tipo": veiculo.tipo,
                "vaga": veiculo.vaga,
                "horario_entrada": veiculo.horario_entrada,
                "horario_saida": momento,
                "duracao_segundos": int(duracao.total_seconds()),
                "valor": valor,
            }

    def consultar_vagas(self) -> list[Vaga]:
        with self._lock:
            self._carregar_estado()
            return list(self._vagas.values())

    def consultar_veiculos(self) -> list[Veiculo]:
        with self._lock:
            self._carregar_estado()
            return list(self._veiculos.values())

    def buscar_veiculo(self, placa: str) -> Veiculo | None:
        placa_normalizada = Veiculo.validar_placa(placa)
        with self._lock:
            self._carregar_estado()
            return self._veiculos.get(placa_normalizada)

    def consultar_historico(self) -> list[Registro]:
        return self._banco.consultar_historico()

    def alterar_placa(self, placa_atual: str, placa_nova: str) -> Veiculo:
        atual = Veiculo.validar_placa(placa_atual)
        nova = Veiculo.validar_placa(placa_nova)
        with self._lock:
            self._carregar_estado()
            veiculo = self._veiculos.get(atual)
            if veiculo is None:
                raise ValueError(f"Nao ha veiculo estacionado com a placa {atual}.")
            if nova in self._veiculos and nova != atual:
                raise ValueError(f"A placa {nova} ja esta estacionada.")
            self._banco.alterar_placa(atual, nova)
            veiculo.placa = nova
            self._carregar_estado()
            return self._veiculos[nova]

    def configurar_tarifas(self, tarifa_carro: float, tarifa_moto: float) -> None:
        tarifas = {
            "carro": validar_tarifa(tarifa_carro),
            "moto": validar_tarifa(tarifa_moto),
        }
        with self._lock:
            self._banco.salvar_tarifas(tarifas)
            self._carregar_estado()

    def consultar_tarifas(self) -> dict[str, float]:
        with self._lock:
            self._carregar_estado()
            return dict(self._tarifas)

    def relatorio_financeiro(
        self, data: str | None = None
    ) -> dict[str, int | float]:
        return self._banco.obter_relatorio(data)

    @property
    def capacidade(self) -> int:
        return CAPACIDADE_ESTACIONAMENTO
