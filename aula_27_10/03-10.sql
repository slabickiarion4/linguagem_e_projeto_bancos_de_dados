USE aula10;

SELECT * FROM tb_livros WHERE id = 71;

DELETE FROM tb_livros 
WHERE id = 71;

SELECT * FROM tb_livros WHERE titulo = 'O Cortiço';

TRUNCATE TABLE tb_livros;

SELECT COUNT(*) FROM tb_livros;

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

SELECT COUNT(*) FROM tb_livros;

INSERT INTO tb_livros (id, titulo, autor, ano_publicacao, disponivel)
VALUES (72, 'A Montanha Mágica', 'Thomas Mann', 1924, TRUE);

INSERT INTO tb_livros (id, titulo, autor, ano_publicacao, disponivel)
VALUES (73, 'O Lobo da Estepe', 'Hermann Hesse', 1927, FALSE);

INSERT INTO tb_livros (id, titulo, autor, ano_publicacao)
VALUES (74, 'Solaris', 'Stanisław Lem', 1961);

SELECT id, titulo, autor, disponivel FROM tb_livros WHERE id = 74;

INSERT INTO tb_livros (id, titulo, autor, ano_publicacao, disponivel)
VALUES (75, 'O Som e a Fúria', 'William Faulkner', 1929, TRUE);

INSERT INTO tb_livros (id, titulo, autor, ano_publicacao, disponivel)
VALUES (76, 'Horizontes do Amanhã', 'Albert Camus', 2020, FALSE);

SELECT COUNT(*) FROM tb_livros WHERE disponivel = TRUE;

SELECT 
    autor, 
    COUNT(*) AS total_livros
FROM tb_livros
GROUP BY autor
ORDER BY total_livros DESC, autor ASC;

SELECT 
    id, 
    titulo, 
    autor, 
    ano_publicacao
FROM tb_livros
WHERE ano_publicacao = (SELECT MIN(ano_publicacao) FROM tb_livros);

SELECT 
    autor, 
    COUNT(*) AS total_livros
FROM tb_livros
GROUP BY autor
HAVING COUNT(*) > 2;

SELECT * FROM tb_livros WHERE titulo = 'Dom Casmurro';

UPDATE tb_livros 
SET disponivel = FALSE 
WHERE titulo = 'Dom Casmurro';

SELECT * FROM tb_livros WHERE titulo = 'Dom Casmurro';

SELECT * FROM tb_livros WHERE titulo = 'O Cortiço';

UPDATE tb_livros 
SET ano_publicacao = 1891 
WHERE titulo = 'O Cortiço';

SELECT * FROM tb_livros WHERE titulo = 'O Cortiço';

SELECT * FROM tb_livros WHERE id = 6;

UPDATE tb_livros 
SET disponivel = TRUE 
WHERE id = 6;

SELECT * FROM tb_livros WHERE id = 6;

SELECT * FROM tb_livros WHERE autor = 'George Orwell';

UPDATE tb_livros 
SET autor = 'George Orwell (Verificado)' 
WHERE autor = 'George Orwell';

SELECT * FROM tb_livros WHERE autor = 'George Orwell (Verificado)';

SELECT * FROM tb_livros WHERE autor = 'Fiódor Dostoiévski';

UPDATE tb_livros 
SET disponivel = TRUE 
WHERE autor = 'Fiódor Dostoiévski';

SELECT * FROM tb_livros WHERE autor = 'Fiódor Dostoiévski';

SELECT * FROM tb_livros WHERE id = 18;

UPDATE tb_livros 
SET titulo = 'O Senhor dos Anéis: A Sociedade do Anel' 
WHERE id = 18;

SELECT * FROM tb_livros WHERE id = 18;

SELECT * FROM tb_livros WHERE autor = 'J.K. Rowling' AND ano_publicacao < 1999;

UPDATE tb_livros 
SET disponivel = FALSE 
WHERE autor = 'J.K. Rowling' AND ano_publicacao < 1999;

SELECT * FROM tb_livros WHERE autor = 'J.K. Rowling';

SELECT * FROM tb_livros WHERE disponivel = FALSE AND ano_publicacao BETWEEN 1950 AND 2000;

UPDATE tb_livros 
SET disponivel = TRUE 
WHERE disponivel = FALSE AND ano_publicacao BETWEEN 1950 AND 2000;

SELECT * FROM tb_livros WHERE ano_publicacao BETWEEN 1950 AND 2000;

SELECT * FROM tb_livros WHERE autor = 'Victor Hugo';

UPDATE tb_livros 
SET disponivel = FALSE 
WHERE id IN (
    SELECT sub.id 
    FROM (SELECT id FROM tb_livros WHERE autor = 'Victor Hugo') AS sub
);

SELECT * FROM tb_livros WHERE autor = 'Victor Hugo';

SELECT * FROM tb_livros WHERE disponivel = FALSE AND ano_publicacao BETWEEN 1930 AND 1950;

UPDATE tb_livros 
SET disponivel = TRUE 
WHERE id IN (
    SELECT sub.id 
    FROM (SELECT id FROM tb_livros WHERE disponivel = FALSE AND ano_publicacao BETWEEN 1930 AND 1950) AS sub
);

SELECT * FROM tb_livros WHERE ano_publicacao BETWEEN 1930 AND 1950;

SELECT * FROM tb_livros WHERE autor LIKE '%Kafka%';

UPDATE tb_livros 
SET disponivel = TRUE 
WHERE autor LIKE '%Kafka%';

SELECT * FROM tb_livros WHERE autor LIKE '%Kafka%';

SELECT * FROM tb_livros WHERE autor IN ('Dan Brown', 'George Orwell (Verificado)', 'H.G. Wells');

UPDATE tb_livros 
SET disponivel = FALSE 
WHERE autor IN ('Dan Brown', 'George Orwell (Verificado)', 'H.G. Wells');

SELECT * FROM tb_livros WHERE autor IN ('Dan Brown', 'George Orwell (Verificado)', 'H.G. Wells');

SELECT * FROM tb_livros WHERE ano_publicacao BETWEEN 1930 AND 1969;

UPDATE tb_livros 
SET disponivel = TRUE 
WHERE ano_publicacao BETWEEN 1930 AND 1969;

SELECT * FROM tb_livros WHERE ano_publicacao BETWEEN 1930 AND 1969;

SELECT * FROM tb_livros WHERE autor LIKE '%Tolstói%';

UPDATE tb_livros 
SET autor = 'Autor Revisado' 
WHERE autor LIKE '%Tolstói%';

SELECT * FROM tb_livros WHERE autor = 'Autor Revisado';

SELECT * FROM tb_livros WHERE ano_publicacao < 1950 OR titulo LIKE '%Mundo%';

UPDATE tb_livros 
SET disponivel = FALSE 
WHERE ano_publicacao < 1950 OR titulo LIKE '%Mundo%';

SELECT * FROM tb_livros WHERE ano_publicacao < 1950 OR titulo LIKE '%Mundo%';

SELECT * FROM tb_livros WHERE id IN (3, 6, 11, 18, 45);

UPDATE tb_livros 
SET disponivel = TRUE 
WHERE id IN (3, 6, 11, 18, 45);

SELECT * FROM tb_livros WHERE id IN (3, 6, 11, 18, 45);

SELECT * FROM tb_livros WHERE titulo LIKE '%Senhor%' OR titulo LIKE '%Nárnia%';

UPDATE tb_livros 
SET titulo = CONCAT(titulo, ' (Coleção Especial)') 
WHERE titulo LIKE '%Senhor%' OR titulo LIKE '%Nárnia%';

SELECT * FROM tb_livros WHERE titulo LIKE '%Coleção Especial%';

SELECT * FROM tb_livros WHERE titulo = 'O Código Da Vinci';

DELETE FROM tb_livros 
WHERE titulo = 'O Código Da Vinci';

SELECT * FROM tb_livros WHERE titulo = 'O Código Da Vinci';

SELECT * FROM tb_livros WHERE autor = 'H.G. Wells' AND disponivel = FALSE;

DELETE FROM tb_livros 
WHERE autor = 'H.G. Wells' AND disponivel = FALSE;

SELECT * FROM tb_livros WHERE autor = 'H.G. Wells';

SELECT * FROM tb_livros WHERE autor = 'Eça de Queirós';

DELETE FROM tb_livros 
WHERE autor = 'Eça de Queirós';

SELECT * FROM tb_livros WHERE autor = 'Eça de Queirós';

SELECT * FROM tb_livros WHERE ano_publicacao < 0;

DELETE FROM tb_livros 
WHERE ano_publicacao < 0;

SELECT * FROM tb_livros WHERE ano_publicacao < 0;

SELECT * FROM tb_livros WHERE autor = 'José de Alencar' AND disponivel = TRUE;

DELETE FROM tb_livros 
WHERE autor = 'José de Alencar' AND disponivel = TRUE;

SELECT * FROM tb_livros WHERE autor = 'José de Alencar';

SELECT * FROM tb_livros WHERE autor IN ('Victor Hugo', 'Franz Kafka') AND disponivel = FALSE;

DELETE FROM tb_livros 
WHERE autor IN ('Victor Hugo', 'Franz Kafka') AND disponivel = FALSE;

SELECT * FROM tb_livros WHERE autor IN ('Victor Hugo', 'Franz Kafka');

SELECT * FROM tb_livros WHERE disponivel = FALSE AND ano_publicacao BETWEEN 1800 AND 1900;

DELETE FROM tb_livros 
WHERE disponivel = FALSE AND ano_publicacao BETWEEN 1800 AND 1900;

SELECT * FROM tb_livros WHERE disponivel = FALSE AND ano_publicacao BETWEEN 1800 AND 1900;

SELECT * FROM tb_livros WHERE disponivel = FALSE AND ano_publicacao < 1900;

DELETE FROM tb_livros 
WHERE disponivel = FALSE AND ano_publicacao < 1900;

SELECT * FROM tb_livros WHERE disponivel = FALSE AND ano_publicacao < 1900;

SELECT * FROM tb_livros WHERE disponivel = FALSE AND ano_publicacao >= 2000;

DELETE FROM tb_livros 
WHERE disponivel = FALSE AND ano_publicacao >= 2000;

SELECT * FROM tb_livros WHERE disponivel = FALSE AND ano_publicacao >= 2000;

SELECT autor, COUNT(*) 
FROM tb_livros 
GROUP BY autor 
HAVING COUNT(*) > 2;

DELETE FROM tb_livros 
WHERE autor IN (
    SELECT sub.autor 
    FROM (
        SELECT autor 
        FROM tb_livros 
        GROUP BY autor 
        HAVING COUNT(*) > 2
    ) AS sub
);

SELECT autor, COUNT(*) FROM tb_livros GROUP BY autor HAVING COUNT(*) > 2;

SELECT COUNT(*) FROM tb_livros;

DELETE FROM tb_livros 
WHERE autor NOT LIKE '%J.K. Rowling%';

SELECT 
    id, 
    titulo, 
    autor, 
    ano_publicacao, 
    disponivel 
FROM tb_livros
ORDER BY id ASC;
