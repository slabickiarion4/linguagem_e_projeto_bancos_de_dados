# Casos de teste do ParkControl

Os testes automatizados usam um banco SQLite temporario, isolado do banco da aplicacao. Resultados registrados abaixo correspondem a `python -m unittest discover -s testes -v`.

| Identificacao | Descricao e entrada utilizada | Resultado esperado | Resultado obtido | Status |
|---|---|---|---|---|
| TESTE 01 | Registrar o carro ABC1234 as 10:00. | Veiculo registrado na vaga 01, que fica ocupada. | Objeto Carro criado na vaga 01; vaga marcada como ocupada. | APROVADO |
| TESTE 02 | Registrar a moto DEF1G23 as 10:00. | Moto registrada e vaga ocupada. | Objeto Moto criado na vaga 01; vaga marcada como ocupada. | APROVADO |
| TESTE 03 | Registrar 20 carros e tentar um 21o. | 21a entrada recusada; permanecem 20 veiculos. | A tentativa excedente levantou ValueError; 20 veiculos permaneceram registrados. | APROVADO |
| TESTE 04 | Registrar ABC1234 e tentar novamente ABC-1234. | Segunda entrada recusada como placa duplicada. | A placa normalizada foi identificada como duplicada e a entrada foi recusada. | APROVADO |
| TESTE 05 | Comparar carro e moto por 1 hora e 1 segundo. | Carro cobra R$ 16,00 e moto R$ 10,00, pelas tarifas padrao. | Calculos retornaram R$ 16,00 para Carro e R$ 10,00 para Moto. | APROVADO |
| TESTE 06 | Registrar carro e efetuar saida apos 1 hora e 1 minuto. | Valor de R$ 16,00 calculado e vaga liberada. | Saida calculou R$ 16,00, liberou a vaga e atualizou o faturamento. | APROVADO |
| TESTE 07 | Tentar placa vazia, tipo bicicleta e saida de placa inexistente. | Entradas invalidas recusadas sem alterar o estacionamento. | As tres operacoes levantaram ValueError e nao criaram movimentacao. | APROVADO |
| TESTE 08 | Alterar ABC1234 para XYZ9876 e sair com a nova placa. | Placa ativa atualizada; historico conserva placa de entrada e registra placa de saida. | Busca pela placa antiga deixou de retornar veiculo; historico guardou ABC1234 e XYZ9876. | APROVADO |
| TESTE 09 | Salvar tarifas, reiniciar servico, sair e informar tarifa negativa. | Tarifas e veiculo ativo persistem; tarifa invalida e recusada. | Tarifas/veiculo foram recuperados, saida aplicou R$ 9,50 e tarifa negativa foi recusada. | APROVADO |
| TESTE 10 | Construir veiculo com vaga 21 e atribuir texto ao horario de entrada. | Validacoes de vaga e horario recusam os valores. | Ambas as operacoes levantaram ValueError. | APROVADO |
| WEB 01 | Consultar as nove paginas e `GET /api/dashboard`, `GET /api/vagas`. | Paginas renderizadas; API informa capacidade 20 e lista 20 vagas. | Teste Flask recebeu HTTP 200 nas paginas e API retornou 20 vagas livres. | APROVADO |
| WEB 02 | Via API, cadastrar carro, repetir placa, pedir previa, confirmar saida e consultar historico. | Entrada HTTP 201; duplicidade recusada HTTP 400; saida fecha a movimentacao e libera a vaga. | Todos os status, valor minimo e estado final foram confirmados com banco temporario. | APROVADO |
| WEB 03 | Alterar placa de moto ativa, configurar tarifas, tentar tarifa zero e fechar saida. | Placa e tarifas validas persistem; tarifa zero e recusada; relatorio soma a receita do dia. | API atualizou placa/tarifas; tarifa invalida retornou HTTP 400 e receita diaria foi correta. | APROVADO |
| WEB 04 | Solicitar saida inexistente, rota inexistente e data de relatorio invalida. | API retorna erros JSON com HTTP 400/404, sem encerrar aplicacao. | Respostas JSON e codigos esperados foram verificados pelo cliente Flask. | APROVADO |
