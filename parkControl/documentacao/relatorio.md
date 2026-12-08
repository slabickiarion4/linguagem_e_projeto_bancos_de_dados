# Relatorio academico — Grupo 10: Estacionamento

## Identificacao

**Projeto:** ParkControl
**Disciplina:** Programacao Orientada a Objetos com Python
**Grupo:** 10 — Estacionamento

## Problema e objetivo geral

O estacionamento precisa controlar vinte vagas, registrar a entrada e a saida de carros e motos, calcular a permanencia e manter historico e faturamento mesmo apos o encerramento do programa. O objetivo e automatizar esse controle em uma aplicacao web responsiva, com API Flask, SQLite persistente e uma interface cliente em HTML, CSS e JavaScript.

## Objetivos especificos e publico-alvo

- Registrar, localizar, alterar e liberar veiculos estacionados.
- Aplicar tarifa por hora iniciada e permanencia minima de uma hora.
- Consultar ocupacao, historico e relatorio financeiro persistidos.
- Demonstrar os quatro pilares da POO em classes com responsabilidades do dominio.
- Atender funcionarios e administradores de um estacionamento de pequeno porte.

## Regras de negocio

1. A capacidade e de 20 vagas numeradas de 1 a 20.
2. Sao aceitos carros e motos; uma placa valida nao pode aparecer duas vezes entre os veiculos ativos.
3. Cada veiculo ocupa exatamente uma vaga e cada vaga comporta no maximo um veiculo.
4. A entrada e recusada se a placa ou o tipo forem invalidos ou nao houver vaga.
5. A tarifa e configuravel por tipo; os valores iniciais sao R$ 8,00/h para carro e R$ 5,00/h para moto.
6. Cobra-se no minimo uma hora e arredonda-se cada fracao para a proxima hora iniciada.
7. A saida nao pode anteceder a entrada; apos a transacao bem-sucedida, o veiculo e removido da lista ativa e a vaga e liberada.
8. A troca da placa atualiza o veiculo ativo sem apagar a placa originalmente informada na movimentacao.

## Tecnologias

Python 3.10 ou superior, Flask, `abc`, `datetime`, SQLite (`sqlite3`), `unittest`, HTML5, CSS3, JavaScript e PlantUML para o diagrama. Flask e a unica dependencia Python externa; o frontend usa Fetch API e nao depende de framework JavaScript.

## Modelagem de classes

- **Veiculo:** classe abstrata com placa, horario de entrada, vaga, tarifa e calculo comum de horas faturadas.
- **Carro / Moto:** especializacoes concretas, com identificacao do tipo e implementacao do calculo polimorfico.
- **Vaga:** mantem numero e ocupacao, associa o veiculo e controla ocupacao/liberacao.
- **Registro:** representa a movimentacao, seus horarios, vaga, duracao, valores e placas de entrada/saida.
- **Estacionamento:** coordena regras, estado observado, consultas, tarifas, previa de saida e relatorios.
- **BancoDados:** cria o esquema SQLite e executa consultas e transacoes de persistencia.
- **Rotas Flask:** `routes/pages.py` entrega as paginas e `routes/api.py` converte requisicoes REST em chamadas ao servico e respostas JSON, sem duplicar regras de negocio.

## Aplicacao dos quatro pilares da POO

- **Abstracao:** `Veiculo` herda de `ABC` e declara `tipo` e `calcular_valor` abstratos. Nao pode ser instanciada diretamente; define o contrato comum que `Carro` e `Moto` cumprem.
- **Encapsulamento:** atributos de estado do veiculo e da vaga sao privados por convencao (`_placa`, `_vaga`, `_veiculo`) e acessados por properties. As properties e os metodos validam placa, data/hora, tarifa, numero de vaga e ocupacao.
- **Heranca:** `Carro` e `Moto` reutilizam os dados, validacao e regra de arredondamento de `Veiculo`, sem repetir a logica comum.
- **Polimorfismo:** `calcular_valores` recebe objetos `Veiculo` de classes diferentes e invoca o mesmo `calcular_valor`; cada tipo fornece sua tarifa e comportamento concreto. A saida do estacionamento usa essa funcao.

## Funcionalidades

A interface web responsiva oferece Dashboard, mapa de vagas, formularios de entrada e saida com confirmacao, consulta e busca de veiculos, alteracao de placa, historico, configuracoes de tarifas e relatorios financeiros. A API Flask responde com JSON e codigos HTTP adequados; o JavaScript usa Fetch API. A CLI anterior permanece disponivel opcionalmente via `python -m src.main`.

## Banco de dados

O banco `parkcontrol.db` e criado na raiz do projeto na primeira execucao. As tabelas `vagas`, `veiculos_estacionados`, `movimentacoes` e `configuracoes` guardam estado e historico. A entrada, saida e troca de placa usam transacoes, consultas parametrizadas e restricoes de chave/duplicidade. A placa original da entrada e preservada no historico; a placa usada ao sair fica registrada separadamente.

## Testes realizados

Os testes `unittest` usam arquivo SQLite temporario. Cobrem classe abstrata, calculo e arredondamento de tarifa, entrada dos dois tipos, lotacao, duplicidade, saida/liberacao, validacoes, alteracao de placa, persistencia e relatorios, alem das paginas Flask e endpoints JSON. Consulte `casos_de_teste.md` para entradas e resultados verificados.

## Conclusao

O ParkControl separa modelo, regras de negocio, persistencia, rotas web e interface. Essa organizacao viabiliza a demonstracao dos conceitos de POO e das regras praticas do estacionamento, mantendo dados e historico entre execucoes.
