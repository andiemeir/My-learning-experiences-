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


-- MySQL dump 10.13  Distrib 8.4.3, for Win64 (x86_64)
--
-- Host: localhost    Database: despensa
-- ------------------------------------------------------
-- Server version	8.4.3

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Dumping data for table `familia`
--

LOCK TABLES `familia` WRITE;
/*!40000 ALTER TABLE `familia` DISABLE KEYS */;
INSERT  IGNORE INTO `familia` (`id`, `descricao`) VALUES (1,'Bebidas'),(10,'Carne'),(2,'Congelados'),(8,'Frutas'),(3,'Higiene'),(4,'Lacticinios'),(12,'Legumes'),(5,'Limpeza'),(6,'Mercearia'),(7,'Outros'),(11,'Peixe'),(9,'Verdes');
/*!40000 ALTER TABLE `familia` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `produto`
--

LOCK TABLES `produto` WRITE;
/*!40000 ALTER TABLE `produto` DISABLE KEYS */;
INSERT  IGNORE INTO `produto` (`id`, `nome`, `unidade`, `quantidade`, `stock_minimo`, `familia_id`) VALUES (1,'Bananas','un.',4.00,1.00,8),(2,'Peras','un.',3.00,1.00,8),(3,'Maçãs','un.',1.00,1.00,8),(4,'Laranjas','un.',3.00,1.00,8),(5,'Limões','un.',5.00,1.00,8),(6,'Pêssegos','un.',3.00,1.00,8),(7,'Uvas','un.',1.00,1.00,8),(8,'Cerejas','un.',12.00,1.00,8),(9,'Morangos','un.',18.00,1.00,8),(10,'Batatas','un.',20.00,1.00,12),(11,'Cenouras','un.',3.00,1.00,12),(12,'Pepino','un.',1.00,1.00,12),(13,'Alface','un.',1.00,1.00,9),(14,'Tomate','un.',1.00,1.00,12),(15,'Alho','un.',3.00,1.00,12),(16,'Hamburgueres','un.',5.00,1.00,10),(19,'Frango desfiado cozinhado','un.',1.00,1.00,10),(20,'Queijo Ralado','un.',1.00,1.00,4),(21,'Brócolos','un.',1.00,1.00,2),(22,'Mistura Legumes','un.',1.00,1.00,2),(23,'Baguetes','un.',4.00,1.00,2),(24,'Feijão cozido','un.',1.00,1.00,2),(25,'Ovos','un.',10.00,1.00,7),(26,'Bacon cubos','un.',1.00,1.00,10),(27,'Fiambre','un.',1.00,1.00,10),(28,'Atum','un.',1.00,1.00,11),(29,'Feijão preto','un.',1.00,1.00,6),(30,'Grão de bico','un.',1.00,1.00,6),(31,'Grão cozido','un.',1.00,1.00,6),(32,'Milho','un.',1.00,1.00,6),(33,'Tomate triturado','un.',1.00,1.00,6),(34,'Polpa tomate','un.',1.00,1.00,6),(35,'Molho napolitana','un.',1.00,1.00,6),(36,'Molho Francesinha','un.',1.00,1.00,6),(37,'Pizza fiambre queijo','un.',1.00,1.00,2),(38,'Leite sem lactose','un.',5.00,1.00,4),(39,'Bebida de Amêndoa','un.',1.00,1.00,7),(40,'Natas culinária','un.',2.00,1.00,4),(41,'Iogurtes liquidos','un.',3.00,1.00,4),(42,'Iogurtes aromas','un.',5.00,1.00,4),(43,'Humus','un.',1.00,1.00,7),(44,'Esparguete','un.',2.00,1.00,6),(45,'Arroz','un.',1.00,1.00,6),(46,'Aveia','un.',1.00,1.00,6),(47,'Lentilhas','un.',1.00,1.00,6);
/*!40000 ALTER TABLE `produto` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping data for table `movimento_stock`
--

LOCK TABLES `movimento_stock` WRITE;
/*!40000 ALTER TABLE `movimento_stock` DISABLE KEYS */;
/*!40000 ALTER TABLE `movimento_stock` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-07-30 15:55:06


