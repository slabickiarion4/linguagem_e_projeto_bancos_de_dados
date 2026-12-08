import sqlite3

from src.services.estacionamento import Estacionamento


def _exibir_menu() -> None:
    print(
        "\n=== PARKCONTROL ===\n"
        "1 - Registrar entrada de veiculo\n"
        "2 - Registrar saida de veiculo\n"
        "3 - Consultar vagas\n"
        "4 - Consultar veiculos estacionados\n"
        "5 - Consultar historico\n"
        "6 - Buscar veiculo pela placa\n"
        "7 - Alterar placa de veiculo\n"
        "8 - Configurar tarifas\n"
        "9 - Relatorio financeiro\n"
        "0 - Encerrar sistema"
    )


def _entrada(estacionamento: Estacionamento) -> None:
    placa = input("Placa: ")
    tipo = input("Tipo (carro/moto): ")
    veiculo = estacionamento.registrar_entrada(placa, tipo)
    print(
        f"Entrada registrada: {veiculo.tipo} {veiculo.placa}, "
        f"vaga {veiculo.vaga:02d}, "
        f"horario {veiculo.horario_entrada:%d/%m/%Y %H:%M:%S}."
    )


def _saida(estacionamento: Estacionamento) -> None:
    placa = input("Placa: ")
    registro = estacionamento.registrar_saida(placa)
    print("\n--- COMPROVANTE DE SAIDA ---")
    print(f"Placa: {registro.placa_saida or registro.placa}")
    print(f"Tipo: {registro.tipo}")
    print(f"Vaga: {registro.vaga:02d}")
    print(f"Entrada: {registro.horario_entrada:%d/%m/%Y %H:%M:%S}")
    print(f"Saida: {registro.horario_saida:%d/%m/%Y %H:%M:%S}")
    print(f"Permanencia: {registro.tempo_permanencia}")
    print(f"Valor: R$ {registro.valor:.2f}")
    print("Vaga liberada.")


def _consultar_vagas(estacionamento: Estacionamento) -> None:
    for vaga in estacionamento.consultar_vagas():
        situacao = "OCUPADA" if vaga.ocupada else "DISPONIVEL"
        print(f"VAGA {vaga.numero:02d} - {situacao}")


def _consultar_veiculos(estacionamento: Estacionamento) -> None:
    veiculos = estacionamento.consultar_veiculos()
    if not veiculos:
        print("Nao ha veiculos estacionados.")
        return
    for veiculo in veiculos:
        print(
            f"{veiculo.placa} - {veiculo.tipo} - vaga {veiculo.vaga:02d} - "
            f"entrada {veiculo.horario_entrada:%d/%m/%Y %H:%M:%S}"
        )


def _consultar_historico(estacionamento: Estacionamento) -> None:
    registros = estacionamento.consultar_historico()
    if not registros:
        print("Ainda nao ha movimentacoes registradas.")
        return
    for registro in registros:
        placa_saida = registro.placa_saida or registro.placa
        saida = (
            registro.horario_saida.strftime("%d/%m/%Y %H:%M:%S")
            if registro.horario_saida
            else "em andamento"
        )
        valor = f"R$ {registro.valor:.2f}" if registro.valor is not None else "pendente"
        print(
            f"#{registro.id} - {registro.tipo} - entrada {registro.placa} - "
            f"saida {placa_saida} - vaga {registro.vaga:02d} - "
            f"entrada {registro.horario_entrada:%d/%m/%Y %H:%M:%S} - "
            f"saida {saida} - valor {valor}"
        )


def _buscar_veiculo(estacionamento: Estacionamento) -> None:
    veiculo = estacionamento.buscar_veiculo(input("Placa: "))
    if veiculo is None:
        print("Veiculo nao encontrado entre os estacionados.")
        return
    print(
        f"{veiculo.placa} - {veiculo.tipo} - vaga {veiculo.vaga:02d} - "
        f"entrada {veiculo.horario_entrada:%d/%m/%Y %H:%M:%S}"
    )


def _alterar_placa(estacionamento: Estacionamento) -> None:
    atual = input("Placa atual: ")
    nova = input("Nova placa: ")
    veiculo = estacionamento.alterar_placa(atual, nova)
    print(f"Placa atualizada para {veiculo.placa}; historico de entrada preservado.")


def _configurar_tarifas(estacionamento: Estacionamento) -> None:
    atual = estacionamento.consultar_tarifas()
    print(
        f"Tarifas atuais: carro R$ {atual['carro']:.2f}/h; "
        f"moto R$ {atual['moto']:.2f}/h."
    )
    carro = float(input("Nova tarifa para carro: R$ ").replace(",", "."))
    moto = float(input("Nova tarifa para moto: R$ ").replace(",", "."))
    estacionamento.configurar_tarifas(carro, moto)
    print("Tarifas atualizadas.")


def _relatorio(estacionamento: Estacionamento) -> None:
    relatorio = estacionamento.relatorio_financeiro()
    print("\n--- RELATORIO FINANCEIRO ---")
    print(f"Veiculos atendidos: {relatorio['total_veiculos']}")
    print(f"Carros: {relatorio['carros']}")
    print(f"Motos: {relatorio['motos']}")
    print(f"Vagas ocupadas: {relatorio['vagas_ocupadas']}")
    print(f"Vagas disponiveis: {relatorio['vagas_disponiveis']}")
    print(f"Taxa de ocupacao atual: {relatorio['taxa_ocupacao']:.2f}%")
    print(f"Faturamento total: R$ {relatorio['faturamento']:.2f}")
    print(f"Faturamento com carros: R$ {relatorio['faturamento_carros']:.2f}")
    print(f"Faturamento com motos: R$ {relatorio['faturamento_motos']:.2f}")


def executar() -> None:
    estacionamento = Estacionamento()
    operacoes = {
        "1": _entrada,
        "2": _saida,
        "3": _consultar_vagas,
        "4": _consultar_veiculos,
        "5": _consultar_historico,
        "6": _buscar_veiculo,
        "7": _alterar_placa,
        "8": _configurar_tarifas,
        "9": _relatorio,
    }
    while True:
        _exibir_menu()
        try:
            opcao = input("Escolha uma opcao: ").strip()
            if opcao == "0":
                print("Sistema encerrado.")
                break
            operacao = operacoes.get(opcao)
            if operacao is None:
                print("Opcao invalida. Tente novamente.")
                continue
            operacao(estacionamento)
        except (ValueError, sqlite3.Error) as erro:
            print(f"Operacao nao realizada: {erro}")
        except (EOFError, KeyboardInterrupt):
            print("\nSistema encerrado.")
            break


if __name__ == "__main__":
    executar()
