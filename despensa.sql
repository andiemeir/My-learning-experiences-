CREATE DATABASE IF NOT EXISTS despensa
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'app'@'localhost' IDENTIFIED BY 'app';
GRANT ALL PRIVILEGES ON despensa.* TO 'app'@'localhost';
FLUSH PRIVILEGES;

USE despensa;

CREATE TABLE IF NOT EXISTS familia (
    id INT NOT NULL AUTO_INCREMENT,
    descricao VARCHAR(100) NOT NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uq_familia_descricao (descricao)
);

CREATE TABLE IF NOT EXISTS produto (
    id INT NOT NULL AUTO_INCREMENT,
    nome VARCHAR(120) NOT NULL,
    unidade VARCHAR(20) NOT NULL DEFAULT 'un.',
    quantidade DECIMAL(10,2) NOT NULL DEFAULT 0,
    stock_minimo DECIMAL(10,2) NOT NULL DEFAULT 0,
    familia_id INT NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uq_produto_nome (nome),
    CONSTRAINT fk_produto_familia
        FOREIGN KEY (familia_id) REFERENCES familia(id)
        ON UPDATE CASCADE
        ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS movimento_stock (
    id INT NOT NULL AUTO_INCREMENT,
    produto_id INT NOT NULL,
    tipo ENUM('entrada', 'consumo') NOT NULL,
    quantidade DECIMAL(10,2) NOT NULL,
    criado_em TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    CONSTRAINT fk_movimento_produto
        FOREIGN KEY (produto_id) REFERENCES produto(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS receita (
    id INT NOT NULL AUTO_INCREMENT,
    nome VARCHAR(200) NOT NULL,
    categoria VARCHAR(100) NULL,
    preparacao VARCHAR(50) NULL,
    cozedura VARCHAR(50) NULL,
    serve VARCHAR(50) NULL,
    instrucoes LONGTEXT NULL,
    notas LONGTEXT NULL,
    criada_em VARCHAR(50) NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uq_receita_nome (nome)
);

CREATE TABLE IF NOT EXISTS receita_ingrediente (
    id INT NOT NULL AUTO_INCREMENT,
    receita_id INT NOT NULL,
    nome VARCHAR(255) NOT NULL,
    quantidade VARCHAR(50) NULL,
    unidade VARCHAR(80) NULL,
    notas VARCHAR(500) NULL,
    produto_id INT NULL,
    PRIMARY KEY (id),
    CONSTRAINT fk_receita_ingrediente_receita
        FOREIGN KEY (receita_id) REFERENCES receita(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT fk_receita_ingrediente_produto
        FOREIGN KEY (produto_id) REFERENCES produto(id)
        ON UPDATE CASCADE
        ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS ingrediente_correspondencia (
    id INT NOT NULL AUTO_INCREMENT,
    nome_ingrediente VARCHAR(255) NOT NULL,
    produto_id INT NOT NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uq_correspondencia_nome (nome_ingrediente),
    CONSTRAINT fk_correspondencia_produto
        FOREIGN KEY (produto_id) REFERENCES produto(id)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);

CREATE OR REPLACE VIEW vw_lista_compras AS
SELECT
    p.id,
    p.nome,
    p.unidade,
    p.quantidade,
    p.stock_minimo,
    GREATEST(p.stock_minimo - p.quantidade, 1) AS quantidade_recomendada,
    COALESCE(f.descricao, 'Sem família') AS familia
FROM produto AS p
LEFT JOIN familia AS f ON f.id = p.familia_id
WHERE p.quantidade <= p.stock_minimo;

INSERT IGNORE INTO familia (descricao) VALUES
('Bebidas'),
('Congelados'),
('Higiene'),
('Lacticinios'),
('Limpeza'),
('Mercearia'),
('Outros');
