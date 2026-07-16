CREATE DATABASE IF NOT EXISTS catalogo
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'app'@'localhost'
IDENTIFIED BY 'app';

GRANT ALL PRIVILEGES
ON catalogo.*
TO 'app'@'localhost';

FLUSH PRIVILEGES;

USE catalogo;

CREATE TABLE IF NOT EXISTS jogos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(100) NOT NULL,
    plataforma VARCHAR(50) NOT NULL
);

INSERT INTO jogos (titulo, plataforma) VALUES
('Astro Quest', 'PC'),
('Speed Circuit', 'PlayStation 5'),
('Pixel Kingdom', 'Nintendo Switch');
