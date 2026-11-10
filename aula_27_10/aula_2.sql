CREATE DATABASE IF NOT EXISTS aula10;
USE aula10;

DROP TABLE IF EXISTS tb_livros;

CREATE TABLE tb_livros (
    id INT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    autor VARCHAR(100) NOT NULL,
    ano_publicacao INT,
    disponivel BOOLEAN DEFAULT TRUE
);

INSERT INTO tb_livros (id, titulo, autor, ano_publicacao, disponivel)
VALUES
    (1, 'Dom Casmurro', 'Machado de Assis', 1899, TRUE),
    (2, 'Memórias Póstumas de Brás Cubas', 'Machado de Assis', 1881, TRUE),
    (3, 'O Cortiço', 'Aluísio Azevedo', 1890, FALSE),
    (4, 'Iracema', 'José de Alencar', 1865, TRUE),
    (5, 'Grande Sertão: Veredas', 'João Guimarães Rosa', 1956, TRUE),
    (6, 'Vidas Secas', 'Graciliano Ramos', 1938, FALSE),
    (7, 'Capitães da Areia', 'Jorge Amado', 1937, TRUE),
    (8, 'O Guarani', 'José de Alencar', 1857, FALSE),
    (9, 'A Hora da Estrela', 'Clarice Lispector', 1977, TRUE),
    (10, 'O Primo Basílio', 'Eça de Queirós', 1878, TRUE),
    (11, 'Os Maias', 'Eça de Queirós', 1888, FALSE),
    (12, 'Cem Anos de Solidão', 'Gabriel García Márquez', 1967, TRUE),
    (13, 'O Amor nos Tempos do Cólera', 'Gabriel García Márquez', 1985, FALSE),
    (14, '1984', 'George Orwell', 1949, TRUE),
    (15, 'A Revolução dos Bichos', 'George Orwell', 1945, TRUE),
    (16, 'O Pequeno Príncipe', 'Antoine de Saint-Exupéry', 1943, FALSE),
    (17, 'O Hobbit', 'J.R.R. Tolkien', 1937, TRUE),
    (18, 'O Senhor dos Anéis', 'J.R.R. Tolkien', 1954, FALSE),
    (19, 'Harry Potter e a Pedra Filosofal', 'J.K. Rowling', 1997, TRUE),
    (20, 'Harry Potter e o Prisioneiro de Azkaban', 'J.K. Rowling', 1999, FALSE),
    (21, 'Dom Quixote', 'Miguel de Cervantes', 1605, TRUE),
    (22, 'A Divina Comédia', 'Dante Alighieri', 1320, FALSE),
    (23, 'Ilíada', 'Homero', -750, TRUE),
    (24, 'Odisséia', 'Homero', -725, TRUE),
    (25, 'Orgulho e Preconceito', 'Jane Austen', 1813, FALSE),
    (26, 'Frankenstein', 'Mary Shelley', 1818, TRUE),
    (27, 'Drácula', 'Bram Stoker', 1897, FALSE),
    (28, 'O Nome da Rosa', 'Umberto Eco', 1980, TRUE),
    (29, 'As Crônicas de Nárnia', 'C.S. Lewis', 1950, FALSE),
    (30, 'O Código Da Vinci', 'Dan Brown', 2003, TRUE),
    (31, 'A Menina que Roubava Livros', 'Markus Zusak', 2005, FALSE),
    (32, 'A Sombra do Vento', 'Carlos Ruiz Zafón', 2001, TRUE),
    (33, 'O Caçador de Pipas', 'Khaled Hosseini', 2003, TRUE),
    (34, 'A Cidade e as Serras', 'Eça de Queirós', 1901, FALSE),
    (35, 'Ensaio sobre a Cegueira', 'José Saramago', 1995, TRUE),
    (36, 'O Processo', 'Franz Kafka', 1925, FALSE),
    (37, 'A Metamorfose', 'Franz Kafka', 1915, TRUE),
    (38, 'Os Miseráveis', 'Victor Hugo', 1862, FALSE),
    (39, 'O Corcunda de Notre-Dame', 'Victor Hugo', 1831, TRUE),
    (40, 'A Arte da Guerra', 'Sun Tzu', -500, FALSE),
    (41, 'O Príncipe', 'Maquiavel', 1532, TRUE),
    (42, 'Os Três Mosqueteiros', 'Alexandre Dumas', 1844, TRUE),
    (43, 'Vinte Mil Léguas Submarinas', 'Júlio Verne', 1870, FALSE),
    (44, 'A Volta ao Mundo em 80 Dias', 'Júlio Verne', 1873, TRUE),
    (45, 'Admirável Mundo Novo', 'Aldous Huxley', 1932, FALSE),
    (46, 'Os Irmãos Karamázov', 'Fiódor Dostoiévski', 1880, TRUE),
    (47, 'Crime e Castigo', 'Fiódor Dostoiévski', 1866, FALSE),
    (48, 'Guerra e Paz', 'Liev Tolstói', 1869, TRUE),
    (49, 'Anna Kariênina', 'Liev Tolstói', 1877, FALSE),
    (50, 'O Estrangeiro', 'Albert Camus', 1942, TRUE),
    (51, 'O Velho e o Mar', 'Ernest Hemingway', 1952, FALSE),
    (52, 'O Sol é para Todos', 'Harper Lee', 1960, TRUE),
    (53, 'O Apanhador no Campo de Centeio', 'J.D. Salinger', 1951, FALSE),
    (54, 'Neuromancer', 'William Gibson', 1984, TRUE),
    (55, 'Duna', 'Frank Herbert', 1965, FALSE),
    (56, 'Fahrenheit 451', 'Ray Bradbury', 1953, TRUE),
    (57, 'O Silmarillion', 'J.R.R. Tolkien', 1977, FALSE),
    (58, 'O Homem Invisível', 'H.G. Wells', 1897, TRUE),
    (59, 'O Médico e o Monstro', 'Robert Louis Stevenson', 1886, FALSE),
    (60, 'Moby Dick', 'Herman Melville', 1851, TRUE),
    (61, 'Inferno', 'Dan Brown', 2013, FALSE),
    (62, 'O Chamado de Cthulhu', 'H.P. Lovecraft', 1928, TRUE),
    (63, 'O Poderoso Chefão', 'Mario Puzo', 1969, FALSE),
    (64, 'A Ilha do Tesouro', 'Robert Louis Stevenson', 1883, TRUE),
    (65, 'Os Contos de Canterbury', 'Geoffrey Chaucer', 1400, FALSE),
    (66, 'A Máquina do Tempo', 'H.G. Wells', 1895, TRUE),
    (67, 'As Vinhas da Ira', 'John Steinbeck', 1939, FALSE),
    (68, 'O Peregrino', 'John Bunyan', 1678, TRUE),
    (69, 'A Insustentável Leveza do Ser', 'Milan Kundera', 1980, TRUE),
    (70, 'O Livro do Desassossego', 'Fernando Pessoa', 1980, FALSE),
    (71, 'O Cortiço', 'Aluísio Azevedo', 1890, FALSE);

UPDATE tb_livros 
SET titulo = 'Dom Casmurro - Edição Comentada' 
WHERE id = 1;

UPDATE tb_livros 
SET autor = 'Machado Assis' 
WHERE autor = 'Machado de Assis';

UPDATE tb_livros 
SET autor = 'Machado de Assis' 
WHERE autor = 'Machado Assis';

UPDATE tb_livros 
SET ano_publicacao = 1891 
WHERE titulo = 'O Cortiço';

UPDATE tb_livros 
SET disponivel = FALSE 
WHERE titulo = 'Iracema';

UPDATE tb_livros 
SET titulo = 'Odisseia' 
WHERE titulo = 'Odisséia';

UPDATE tb_livros 
SET disponivel = TRUE 
WHERE autor = 'George Orwell';

UPDATE tb_livros 
SET ano_publicacao = 2000 
WHERE autor = 'J.K. Rowling';

UPDATE tb_livros 
SET disponivel = FALSE 
WHERE ano_publicacao < 1900;

UPDATE tb_livros 
SET disponivel = FALSE 
WHERE autor = 'J.R.R. Tolkien';

UPDATE tb_livros 
SET titulo = 'A Hora da Estrela - Edição Definitiva' 
WHERE titulo = 'A Hora da Estrela';

UPDATE tb_livros 
SET disponivel = TRUE 
WHERE titulo LIKE '%Harry Potter%';

UPDATE tb_livros 
SET titulo = CONCAT(titulo, ' - Volume Único') 
WHERE autor = 'Victor Hugo';

UPDATE tb_livros 
SET titulo = CONCAT('[Kafka] ', titulo) 
WHERE autor = 'Franz Kafka';

UPDATE tb_livros 
SET disponivel = FALSE 
WHERE ano_publicacao BETWEEN 1940 AND 1980;

UPDATE tb_livros 
SET autor = UPPER(autor) 
WHERE autor = 'H.G. Wells';

SELECT 
    autor, 
    COUNT(*) AS total_livros
FROM tb_livros
GROUP BY autor
ORDER BY total_livros DESC, autor ASC;

SELECT 
    autor, 
    COUNT(*) AS total_livros
FROM tb_livros
GROUP BY autor
HAVING COUNT(*) > 2;

SELECT 
    AVG(ano_publicacao) AS media_ano_disponiveis,
    ROUND(AVG(ano_publicacao), 2) AS media_ano_arredondada
FROM tb_livros
WHERE disponivel = TRUE;

SELECT 
    id, 
    titulo, 
    autor, 
    ano_publicacao
FROM tb_livros
WHERE ano_publicacao < (SELECT AVG(ano_publicacao) FROM tb_livros)
ORDER BY ano_publicacao ASC;

SELECT 
    autor, 
    AVG(ano_publicacao) AS media_ano
FROM tb_livros
GROUP BY autor
ORDER BY media_ano DESC;

SELECT 
    id, 
    titulo, 
    autor, 
    ano_publicacao
FROM tb_livros
WHERE titulo LIKE '%e%'
ORDER BY titulo ASC;

SELECT 
    CASE 
        WHEN disponivel = TRUE THEN 'Disponível'
        ELSE 'Indisponível'
    END AS status_disponibilidade,
    COUNT(*) AS total_livros
FROM tb_livros
GROUP BY disponivel;

SELECT 
    FLOOR(ano_publicacao / 100) AS seculo_aproximado,
    COUNT(*) AS quantidade_livros
FROM tb_livros
GROUP BY FLOOR(ano_publicacao / 100)
ORDER BY seculo_aproximado ASC;

SELECT 
    id, 
    titulo, 
    autor, 
    ano_publicacao
FROM tb_livros
WHERE ano_publicacao IN (
    SELECT ano_publicacao
    FROM tb_livros
    GROUP BY ano_publicacao
    HAVING COUNT(*) > 1
)
ORDER BY ano_publicacao ASC, titulo ASC;

SELECT 
    autor
FROM tb_livros
GROUP BY autor
HAVING SUM(disponivel = TRUE) = 0;
