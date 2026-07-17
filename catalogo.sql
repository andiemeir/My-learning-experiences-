CREATE DATABASE IF NOT EXISTS catalogo
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'app'@'localhost' IDENTIFIED BY 'app';
GRANT ALL PRIVILEGES ON catalogo.* TO 'app'@'localhost';
FLUSH PRIVILEGES;

USE catalogo;

CREATE TABLE IF NOT EXISTS familia (
    id INT NOT NULL AUTO_INCREMENT,
    descricao VARCHAR(100) NOT NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uq_familia_descricao (descricao)
);

CREATE TABLE IF NOT EXISTS jogos (
    id INT NOT NULL AUTO_INCREMENT,
    titulo VARCHAR(100) NOT NULL,
    plataforma VARCHAR(50) NOT NULL,
    familia_id INT NULL,
    PRIMARY KEY (id),
    CONSTRAINT fk_jogos_familia
        FOREIGN KEY (familia_id) REFERENCES familia(id)
        ON UPDATE CASCADE
        ON DELETE SET NULL
);

INSERT IGNORE INTO familia (descricao) VALUES
('Ação'), ('Aventura'), ('Desporto'), ('Estratégia'), ('RPG');
