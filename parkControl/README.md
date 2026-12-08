# ParkControl — Grupo 10: Estacionamento

Aplicacao web responsiva para administrar vagas, entradas e saidas, consultar o historico e acompanhar o faturamento de um estacionamento com 20 vagas. A interface Flask consome uma API JSON, enquanto as regras de negocio e os quatro pilares de POO permanecem no backend Python.

## Requisitos

- Python 3.10 ou superior.
- Dependencia web: Flask 3.x.
- SQLite e `unittest` incluidos na biblioteca padrao do Python.
- Nao utiliza frameworks JavaScript nem depende de CDN para apresentar a interface.

## Estrutura

```text
parkControl/
|-- src/
|   |-- app.py
|   |-- config/configuracoes.py
|   |-- database/banco.py
|   |-- models/{veiculo,carro,moto,vaga,registro}.py
|   |-- routes/{api,pages}.py
|   |-- services/estacionamento.py
|   |-- static/{css/style.css,js/app.js,img/parkcontrol.svg}
|   `-- templates/{base,dashboard,vagas,entrada,saida,veiculos,historico,financeiro,configuracoes}.html
|-- documentacao/
|-- testes/{test_api,test_veiculo,test_estacionamento}.py
|-- README.md
`-- requirements.txt
```

## Instalacao e execucao

Abra um terminal na raiz do projeto:

```powershell
python --version
python -m pip install -r requirements.txt
python -m src.app
```

Abra **http://127.0.0.1:5000** no navegador. O SQLite `parkcontrol.db` sera criado na raiz na primeira execucao e mantem dados quando o servidor reinicia. Para desenvolvimento, `python -m src.main` ainda inicia a interface CLI original.

## Paginas e funcionalidades

- **Visao geral:** capacidade, ocupacao, vagas livres, veiculos por tipo e faturamento do dia, carregados da API.
- **Mapa de vagas:** representacao das 20 vagas com situacao, placa e tipo dos veiculos.
- **Registrar entrada:** valida placa e tipo, aloca automaticamente uma vaga e mostra o resultado.
- **Registrar saida:** calcula uma previa; exige confirmacao antes de persistir a saida e liberar a vaga.
- **Veiculos:** consulta veiculos ativos, filtra por placa, expande detalhes e altera placa.
- **Historico:** lista movimentacoes em aberto e concluidas, com permanencia e valor cobrado.
- **Financeiro:** faturamento total e por tipo, resumo do dia selecionado, saidas e ocupacao atual.
- **Configuracoes:** atualiza tarifas persistidas para carro e moto; valores precisam ser maiores que zero.

## API

Os endpoints retornam JSON e usam status HTTP para indicar sucesso e validacao:

| Metodo | Endpoint | Funcao |
|---|---|---|
| GET | `/api/dashboard` | Indicadores do painel |
| GET | `/api/vagas` | Ocupacao e veiculo associado a cada vaga |
| GET | `/api/veiculos?placa=ABC1234` | Veiculos ativos, opcionalmente filtrados |
| POST | `/api/entrada` | Registrar entrada (`placa`, `tipo`) |
| POST | `/api/saida/previa` | Calcular cobranca antes de confirmar (`placa`) |
| POST | `/api/saida` | Registrar saida confirmada (`placa`) |
| PUT | `/api/veiculos/placa` | Alterar placa (`placa_atual`, `placa_nova`) |
| GET | `/api/historico` | Movimentacoes persistidas |
| GET | `/api/relatorio?data=AAAA-MM-DD` | Relatorio e faturamento diario |
| GET/PUT | `/api/configuracoes` | Consultar/alterar tarifas (`carro`, `moto`) |

## Regras de negocio

- Capacidade fixa de 20 vagas, uma vaga por veiculo.
- Placas aceitas: padrao antigo `ABC1234` ou Mercosul `ABC1D23`; hifen apos as tres letras e espacos externos sao normalizados.
- Tarifas iniciais: carro R$ 8,00/h e moto R$ 5,00/h; configuracoes persistidas no SQLite.
- A cobranca considera hora iniciada e no minimo uma hora.
- Saida anterior a entrada, placa estacionada duplicada, placa/tipo invalidos e estacionamento lotado sao recusados.
- Entrada, saida e alteracao da placa preservam consistencia via transacoes; historico conserva a placa original.

## Testes

```powershell
python -m unittest discover -s testes -v
```

Os testes de dominio, API e paginas usam banco SQLite temporario e nao alteram dados reais. Consulte `documentacao/casos_de_teste.md` para entradas e resultados.

## Demonstracao

1. Inicie o servidor e abra o Dashboard para mostrar as 20 vagas livres.
2. Em **Registrar entrada**, cadastre `ABC1234` como carro; repita com `DEF1G23` como moto.
3. Mostre o mapa e os veiculos ativos; tente cadastrar uma placa duplicada.
4. Em **Configuracoes**, ajuste as tarifas; compare os valores exibidos e cobrados por tipo.
5. Em **Registrar saida**, calcule a previa e confirme; demonstre a liberacao da vaga.
6. Abra **Historico** e **Financeiro** para conferir os registros persistidos.
7. Explique `Veiculo` abstrata, encapsulamento por properties, heranca de `Carro`/`Moto` e calculo polimorfico.

## Apresentacao (10 minutos)

- **3 min:** problema, objetivo, regras, classes e PlantUML.
- **4 min:** navegar Dashboard, cadastrar carro/moto, exibir vagas, alterar placa, simular duplicidade e confirmar saida; explicar os quatro pilares.
- **3 min:** explicar Flask/API, persistencia transacional, executar testes e responder perguntas sobre ABC, encapsulamento, heranca e polimorfismo.

## Documentacao

- Relatorio academico: [documentacao/relatorio.md](documentacao/relatorio.md)
- Casos de teste: [documentacao/casos_de_teste.md](documentacao/casos_de_teste.md)
- UML PlantUML e instrucoes: [documentacao/diagrama_classes.puml](documentacao/diagrama_classes.puml) e [documentacao/uml_instrucoes.md](documentacao/uml_instrucoes.md)
- Checklist de validacao: [documentacao/checklist_final.md](documentacao/checklist_final.md)
