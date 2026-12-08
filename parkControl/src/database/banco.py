from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
import sqlite3
from typing import Iterator

from src.config.configuracoes import (
    CAMINHO_BANCO,
    CAPACIDADE_ESTACIONAMENTO,
    TARIFAS_PADRAO,
    validar_tarifa,
)
from src.models.registro import Registro


class BancoDados:
    """Camada de persistencia SQLite e fronteira transacional do sistema."""

    def __init__(self, caminho: str | Path = CAMINHO_BANCO) -> None:
        self.caminho = Path(caminho)
        self.inicializar()

    @contextmanager
    def _conectar(self) -> Iterator[sqlite3.Connection]:
        conexao = sqlite3.connect(str(self.caminho), timeout=10)
        conexao.row_factory = sqlite3.Row
        conexao.execute("PRAGMA foreign_keys = ON")
        try:
            yield conexao
            conexao.commit()
        except Exception:
            conexao.rollback()
            raise
        finally:
            conexao.close()

    def inicializar(self) -> None:
        self.caminho.parent.mkdir(parents=True, exist_ok=True)
        with self._conectar() as conexao:
            conexao.execute(
                """
                CREATE TABLE IF NOT EXISTS vagas (
                    numero INTEGER PRIMARY KEY,
                    ocupada INTEGER NOT NULL DEFAULT 0 CHECK (ocupada IN (0, 1))
                )
                """
            )
            conexao.execute(
                """
                CREATE TABLE IF NOT EXISTS movimentacoes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    placa TEXT NOT NULL,
                    placa_saida TEXT,
                    tipo TEXT NOT NULL CHECK (tipo IN ('carro', 'moto')),
                    horario_entrada TEXT NOT NULL,
                    horario_saida TEXT,
                    vaga INTEGER NOT NULL,
                    duracao_segundos INTEGER,
                    valor REAL,
                    FOREIGN KEY (vaga) REFERENCES vagas(numero)
                )
                """
            )
            conexao.execute(
                """
                CREATE TABLE IF NOT EXISTS veiculos_estacionados (
                    placa TEXT PRIMARY KEY,
                    tipo TEXT NOT NULL CHECK (tipo IN ('carro', 'moto')),
                    horario_entrada TEXT NOT NULL,
                    vaga INTEGER NOT NULL UNIQUE,
                    movimentacao_id INTEGER NOT NULL UNIQUE,
                    FOREIGN KEY (vaga) REFERENCES vagas(numero),
                    FOREIGN KEY (movimentacao_id) REFERENCES movimentacoes(id)
                )
                """
            )
            conexao.execute(
                """
                CREATE TABLE IF NOT EXISTS configuracoes (
                    chave TEXT PRIMARY KEY,
                    valor REAL NOT NULL
                )
                """
            )
            conexao.executemany(
                "INSERT OR IGNORE INTO vagas (numero, ocupada) VALUES (?, 0)",
                [(numero,) for numero in range(1, CAPACIDADE_ESTACIONAMENTO + 1)],
            )
            conexao.executemany(
                "INSERT OR IGNORE INTO configuracoes (chave, valor) VALUES (?, ?)",
                list(TARIFAS_PADRAO.items()),
            )

    def obter_vagas(self) -> list[dict[str, int]]:
        with self._conectar() as conexao:
            linhas = conexao.execute(
                "SELECT numero, ocupada FROM vagas ORDER BY numero"
            ).fetchall()
        return [dict(linha) for linha in linhas]

    def obter_veiculos_estacionados(self) -> list[dict[str, object]]:
        with self._conectar() as conexao:
            linhas = conexao.execute(
                """
                SELECT placa, tipo, horario_entrada, vaga, movimentacao_id
                FROM veiculos_estacionados ORDER BY vaga
                """
            ).fetchall()
        return [dict(linha) for linha in linhas]

    def buscar_veiculo(self, placa: str) -> dict[str, object] | None:
        with self._conectar() as conexao:
            linha = conexao.execute(
                """
                SELECT placa, tipo, horario_entrada, vaga, movimentacao_id
                FROM veiculos_estacionados WHERE placa = ?
                """,
                (placa,),
            ).fetchone()
        return dict(linha) if linha else None

    def registrar_entrada(
        self, placa: str, tipo: str, horario_entrada: datetime
    ) -> tuple[int, int]:
        with self._conectar() as conexao:
            conexao.execute("BEGIN IMMEDIATE")
            duplicado = conexao.execute(
                "SELECT 1 FROM veiculos_estacionados WHERE placa = ?", (placa,)
            ).fetchone()
            if duplicado:
                raise ValueError(f"A placa {placa} ja esta estacionada.")
            vaga = conexao.execute(
                "SELECT numero FROM vagas WHERE ocupada = 0 ORDER BY numero LIMIT 1"
            ).fetchone()
            if vaga is None:
                raise ValueError("Nao ha vagas disponiveis.")
            numero_vaga = int(vaga["numero"])
            cursor = conexao.execute(
                """
                INSERT INTO movimentacoes (placa, tipo, horario_entrada, vaga)
                VALUES (?, ?, ?, ?)
                """,
                (placa, tipo, horario_entrada.isoformat(), numero_vaga),
            )
            movimentacao_id = int(cursor.lastrowid)
            atualizacao = conexao.execute(
                "UPDATE vagas SET ocupada = 1 WHERE numero = ? AND ocupada = 0",
                (numero_vaga,),
            )
            if atualizacao.rowcount != 1:
                raise ValueError("A vaga selecionada nao esta mais disponivel.")
            conexao.execute(
                """
                INSERT INTO veiculos_estacionados
                    (placa, tipo, horario_entrada, vaga, movimentacao_id)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    placa,
                    tipo,
                    horario_entrada.isoformat(),
                    numero_vaga,
                    movimentacao_id,
                ),
            )
        return numero_vaga, movimentacao_id

    def registrar_saida(
        self, placa: str, horario_saida: datetime, valor: float
    ) -> dict[str, object]:
        with self._conectar() as conexao:
            conexao.execute("BEGIN IMMEDIATE")
            linha = conexao.execute(
                """
                SELECT placa, tipo, horario_entrada, vaga, movimentacao_id
                FROM veiculos_estacionados WHERE placa = ?
                """,
                (placa,),
            ).fetchone()
            if linha is None:
                raise ValueError(f"Nao ha veiculo estacionado com a placa {placa}.")
            entrada = datetime.fromisoformat(linha["horario_entrada"])
            if horario_saida < entrada:
                raise ValueError("O horario de saida nao pode anteceder a entrada.")
            duracao_segundos = int((horario_saida - entrada).total_seconds())
            movimentacao_id = int(linha["movimentacao_id"])
            atualizacao = conexao.execute(
                """
                UPDATE movimentacoes
                SET placa_saida = ?, horario_saida = ?, duracao_segundos = ?, valor = ?
                WHERE id = ? AND horario_saida IS NULL
                """,
                (
                    placa,
                    horario_saida.isoformat(),
                    duracao_segundos,
                    valor,
                    movimentacao_id,
                ),
            )
            if atualizacao.rowcount != 1:
                raise ValueError("A movimentacao nao esta aberta para saida.")
            if conexao.execute(
                "DELETE FROM veiculos_estacionados WHERE placa = ?", (placa,)
            ).rowcount != 1:
                raise ValueError("O veiculo estacionado foi alterado durante a saida.")
            if conexao.execute(
                "UPDATE vagas SET ocupada = 0 WHERE numero = ?", (int(linha["vaga"]),)
            ).rowcount != 1:
                raise ValueError("Nao foi possivel liberar a vaga do veiculo.")
        return {
            "id": movimentacao_id,
            "placa": placa,
            "placa_saida": placa,
            "tipo": str(linha["tipo"]),
            "horario_entrada": entrada,
            "horario_saida": horario_saida,
            "vaga": int(linha["vaga"]),
            "duracao_segundos": duracao_segundos,
            "valor": valor,
        }

    def alterar_placa(self, placa_atual: str, placa_nova: str) -> None:
        with self._conectar() as conexao:
            conexao.execute("BEGIN IMMEDIATE")
            atual = conexao.execute(
                "SELECT 1 FROM veiculos_estacionados WHERE placa = ?",
                (placa_atual,),
            ).fetchone()
            if atual is None:
                raise ValueError(f"Nao ha veiculo estacionado com a placa {placa_atual}.")
            duplicado = conexao.execute(
                "SELECT 1 FROM veiculos_estacionados WHERE placa = ?",
                (placa_nova,),
            ).fetchone()
            if duplicado:
                raise ValueError(f"A placa {placa_nova} ja esta estacionada.")
            conexao.execute(
                "UPDATE veiculos_estacionados SET placa = ? WHERE placa = ?",
                (placa_nova, placa_atual),
            )

    def obter_tarifas(self) -> dict[str, float]:
        with self._conectar() as conexao:
            linhas = conexao.execute(
                "SELECT chave, valor FROM configuracoes WHERE chave IN ('carro', 'moto')"
            ).fetchall()
        return {str(linha["chave"]): float(linha["valor"]) for linha in linhas}

    def salvar_tarifas(self, tarifas: dict[str, float]) -> None:
        valores = [
            (tipo, validar_tarifa(tarifas[tipo])) for tipo in ("carro", "moto")
        ]
        with self._conectar() as conexao:
            conexao.executemany(
                """
                INSERT INTO configuracoes (chave, valor) VALUES (?, ?)
                ON CONFLICT(chave) DO UPDATE SET valor = excluded.valor
                """,
                valores,
            )

    def consultar_historico(self) -> list[Registro]:
        with self._conectar() as conexao:
            linhas = conexao.execute(
                """
                SELECT id, placa, placa_saida, tipo, horario_entrada, horario_saida,
                       vaga, duracao_segundos, valor
                FROM movimentacoes ORDER BY id DESC
                """
            ).fetchall()
        return [
            Registro(
                id=int(linha["id"]),
                placa=str(linha["placa"]),
                placa_saida=linha["placa_saida"],
                tipo=str(linha["tipo"]),
                horario_entrada=datetime.fromisoformat(linha["horario_entrada"]),
                horario_saida=(
                    datetime.fromisoformat(linha["horario_saida"])
                    if linha["horario_saida"]
                    else None
                ),
                vaga=int(linha["vaga"]),
                duracao_segundos=linha["duracao_segundos"],
                valor=linha["valor"],
            )
            for linha in linhas
        ]

    def obter_relatorio(self, data: str | None = None) -> dict[str, int | float]:
        with self._conectar() as conexao:
            registros = conexao.execute(
                """
                SELECT COUNT(*) AS total,
                       SUM(CASE WHEN tipo = 'carro' THEN 1 ELSE 0 END) AS carros,
                       SUM(CASE WHEN tipo = 'moto' THEN 1 ELSE 0 END) AS motos,
                       COALESCE(SUM(CASE WHEN horario_saida IS NOT NULL THEN valor ELSE 0 END), 0)
                           AS faturamento,
                       COALESCE(SUM(CASE WHEN tipo = 'carro' AND horario_saida IS NOT NULL
                           THEN valor ELSE 0 END), 0)
                           AS faturamento_carros,
                       COALESCE(SUM(CASE WHEN tipo = 'moto' AND horario_saida IS NOT NULL
                           THEN valor ELSE 0 END), 0)
                           AS faturamento_motos
                FROM movimentacoes
                """
            ).fetchone()
            diarios = conexao.execute(
                """
                SELECT COUNT(*) AS saidas,
                       COALESCE(SUM(valor), 0) AS faturamento,
                       COALESCE(SUM(CASE WHEN tipo = 'carro' THEN valor ELSE 0 END), 0)
                           AS faturamento_carros,
                       COALESCE(SUM(CASE WHEN tipo = 'moto' THEN valor ELSE 0 END), 0)
                           AS faturamento_motos
                FROM movimentacoes
                WHERE horario_saida IS NOT NULL AND substr(horario_saida, 1, 10) = ?
                """,
                (data or datetime.now().date().isoformat(),),
            ).fetchone()
            ocupadas = int(
                conexao.execute(
                    "SELECT COUNT(*) FROM vagas WHERE ocupada = 1"
                ).fetchone()[0]
            )
        disponiveis = CAPACIDADE_ESTACIONAMENTO - ocupadas
        return {
            "total_veiculos": int(registros["total"]),
            "carros": int(registros["carros"] or 0),
            "motos": int(registros["motos"] or 0),
            "vagas_ocupadas": ocupadas,
            "vagas_disponiveis": disponiveis,
            "taxa_ocupacao": round(
                ocupadas / CAPACIDADE_ESTACIONAMENTO * 100, 2
            ),
            "faturamento": round(float(registros["faturamento"]), 2),
            "faturamento_carros": round(
                float(registros["faturamento_carros"]), 2
            ),
            "faturamento_motos": round(
                float(registros["faturamento_motos"]), 2
            ),
            "saidas_dia": int(diarios["saidas"]),
            "faturamento_dia": round(float(diarios["faturamento"]), 2),
            "faturamento_dia_carros": round(
                float(diarios["faturamento_carros"]), 2
            ),
            "faturamento_dia_motos": round(
                float(diarios["faturamento_motos"]), 2
            ),
        }
