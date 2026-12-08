CREATE DATABASE IF NOT EXISTS bd_missoes_loja;
USE bd_missoes_loja;

SELECT nome, preco, FLOOR(preco) AS preco_arredondado_baixo
FROM produtos;

SELECT nome, estoque, FLOOR(estoque / 6) AS caixas_completas
FROM produtos;

SELECT nome, estoque, FLOOR(estoque / 4) AS kits_completos
FROM produtos;

SELECT categoria, AVG(preco) AS preco_medio,
       FLOOR(AVG(preco)) AS preco_medio_arredondado_baixo
FROM produtos
GROUP BY categoria;

SELECT nome, preco, CEILING(preco) AS preco_arredondado_cima
FROM produtos;

SELECT nome, estoque, CEILING(estoque / 6) AS caixas_necessarias
FROM produtos;

SELECT nome, CEILING(25 / 8) AS pacotes_necessarios
FROM produtos;

SELECT nome, preco,
       FLOOR(preco) AS preco_arredondado_baixo,
       CEILING(preco) AS preco_arredondado_cima,
       CEILING(preco) - FLOOR(preco) AS diferenca
FROM produtos;

SELECT categoria, COUNT(*) AS quantidade_produtos
FROM produtos
GROUP BY categoria
HAVING COUNT(*) > 3;

SELECT categoria, SUM(estoque) AS total_estoque
FROM produtos
GROUP BY categoria
HAVING SUM(estoque) > 50;

SELECT categoria, AVG(preco) AS preco_medio
FROM produtos
GROUP BY categoria
HAVING AVG(preco) > 100;

SELECT categoria, SUM(preco * estoque) AS valor_total_estoque
FROM produtos
WHERE estoque > 0
GROUP BY categoria
HAVING SUM(preco * estoque) > 5000;

SELECT nome, estoque,
       CASE
           WHEN estoque = 0 THEN 'Fora de estoque'
           ELSE 'Disponivel'
       END AS classificacao
FROM produtos;

SELECT nome, estoque,
       CASE
           WHEN estoque = 0 THEN 'Esgotado'
           WHEN estoque BETWEEN 1 AND 5 THEN 'Estoque critico'
           WHEN estoque BETWEEN 6 AND 20 THEN 'Estoque moderado'
           ELSE 'Estoque adequado'
       END AS classificacao
FROM produtos;

SELECT nome, preco,
       CASE
           WHEN preco < 100 THEN 'Economico'
           WHEN preco BETWEEN 100 AND 500 THEN 'Intermediario'
           ELSE 'Premium'
       END AS classificacao
FROM produtos;

SELECT nome, estoque,
       GREATEST(20 - estoque, 0) AS quantidade_reposicao
FROM produtos;

SELECT categoria,
       COUNT(*) AS quantidade_produtos,
       SUM(estoque) AS total_unidades_estoque,
       AVG(preco) AS preco_medio,
       CEILING(AVG(preco)) AS preco_medio_arredondado_cima,
       SUM(preco * estoque) AS valor_total_estoque,
       CASE
           WHEN SUM(estoque) < 20 THEN 'Reposicao urgente'
           WHEN SUM(estoque) BETWEEN 20 AND 50 THEN 'Atencao'
           ELSE 'Estoque confortavel'
       END AS classificacao_estoque
FROM produtos
GROUP BY categoria
HAVING COUNT(*) >= 2
ORDER BY total_unidades_estoque ASC;
