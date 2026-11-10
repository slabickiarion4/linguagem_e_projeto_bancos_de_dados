CREATE DATABASE IF NOT EXISTS bd_missoes_loja;
USE bd_missoes_loja;

SELECT 
    nome, 
    preco, 
    FLOOR(preco) AS preco_arredondado_baixo
FROM produtos;

SELECT 
    nome, 
    estoque, 
    FLOOR(estoque / 6) AS caixas_completas
FROM produtos;

SELECT 
    nome, 
    estoque, 
    FLOOR(estoque / 4) AS kits_completos
FROM produtos;

SELECT 
    categoria, 
    AVG(preco) AS media_original, 
    FLOOR(AVG(preco)) AS media_arredondada_baixo
FROM produtos
GROUP BY categoria;

SELECT 
    nome, 
    preco, 
    CEILING(preco) AS preco_arredondado_cima
FROM produtos;

SELECT 
    nome, 
    estoque, 
    CEILING(estoque / 6.0) AS caixas_necessarias
FROM produtos;

SELECT 
    nome, 
    CEILING(25 / 8.0) AS pacotes_a_comprar
FROM produtos;

SELECT 
    nome, 
    preco AS preco_original, 
    FLOOR(preco) AS preco_arredondado_baixo, 
    CEILING(preco) AS preco_arredondado_cima, 
    (CEILING(preco) - FLOOR(preco)) AS diferenca_arredondamentos
FROM produtos;

SELECT 
    categoria, 
    COUNT(*) AS qtd_produtos
FROM produtos
GROUP BY categoria
HAVING COUNT(*) > 3;

SELECT 
    categoria, 
    SUM(estoque) AS total_estoque
FROM produtos
GROUP BY categoria
HAVING SUM(estoque) > 50;

SELECT 
    categoria, 
    AVG(preco) AS preco_medio
FROM produtos
GROUP BY categoria
HAVING AVG(preco) > 100.00;

SELECT 
    categoria, 
    SUM(preco * estoque) AS valor_total_estoque
FROM produtos
WHERE estoque > 0
GROUP BY categoria
HAVING SUM(preco * estoque) > 5000.00;

SELECT 
    nome, 
    estoque,
    CASE 
        WHEN estoque = 0 THEN 'Fora de estoque'
        ELSE 'Disponível'
    END AS classificacao_disponibilidade
FROM produtos;

SELECT 
    nome, 
    estoque,
    CASE 
        WHEN estoque = 0 THEN 'Esgotado'
        WHEN estoque BETWEEN 1 AND 5 THEN 'Estoque crítico'
        WHEN estoque BETWEEN 6 AND 20 THEN 'Estoque moderado'
        ELSE 'Estoque adequado'
    END AS classificacao_nivel_estoque
FROM produtos;

SELECT 
    nome, 
    preco,
    CASE 
        WHEN preco < 100.00 THEN 'Econômico'
        WHEN preco <= 500.00 THEN 'Intermediário'
        ELSE 'Premium'
    END AS classificacao_preco
FROM produtos;

SELECT 
    nome, 
    estoque AS estoque_atual,
    CASE 
        WHEN estoque < 20 THEN 20 - estoque
        ELSE 0
    END AS quantidade_reposicao
FROM produtos;

SELECT 
    categoria,
    COUNT(*) AS total_produtos,
    SUM(estoque) AS total_unidades_estoque,
    ROUND(AVG(preco), 2) AS preco_medio_original,
    CEILING(AVG(preco)) AS preco_medio_arredondado_cima,
    ROUND(SUM(preco * estoque), 2) AS valor_total_estoque,
    CASE 
        WHEN SUM(estoque) < 20 THEN 'Reposição urgente'
        WHEN SUM(estoque) <= 50 THEN 'Atenção'
        ELSE 'Estoque confortável'
    END AS classificacao_estoque
FROM produtos
GROUP BY categoria
HAVING COUNT(*) >= 2
ORDER BY total_unidades_estoque ASC;
