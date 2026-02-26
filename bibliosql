-- MySQL dump 10.13  Distrib 8.0.45, for Linux (x86_64)
--
-- Host: localhost    Database: Biblio
-- ------------------------------------------------------
-- Server version	8.0.45-0ubuntu0.24.04.1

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
-- Table structure for table `Adherent`
--

DROP TABLE IF EXISTS `Adherent`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Adherent` (
  `id_adherent` int NOT NULL AUTO_INCREMENT,
  `nom` varchar(100) NOT NULL,
  PRIMARY KEY (`id_adherent`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Adherent`
--

LOCK TABLES `Adherent` WRITE;
/*!40000 ALTER TABLE `Adherent` DISABLE KEYS */;
INSERT INTO `Adherent` VALUES (1,'jules'),(2,'Souleymane'),(3,'Mamou'),(4,'Pedri'),(5,'Gavi'),(6,'Mamadou');
/*!40000 ALTER TABLE `Adherent` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Document`
--

DROP TABLE IF EXISTS `Document`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Document` (
  `id_doc` int NOT NULL AUTO_INCREMENT,
  `titre` varchar(100) NOT NULL,
  `auteur` varchar(100) NOT NULL,
  `categorie` varchar(100) NOT NULL,
  `disponiblite` tinyint(1) DEFAULT '1',
  `type_doc` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`id_doc`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Document`
--

LOCK TABLES `Document` WRITE;
/*!40000 ALTER TABLE `Document` DISABLE KEYS */;
INSERT INTO `Document` VALUES (1,'vol','jules','amour',1,'Livre'),(2,'livestyle','Franc','mode',1,'Magazine'),(3,'L\'etranger','Albert Camus','Roman',1,'Livre'),(4,'Harry Potter','J.K.Rowling','Fantasy',1,'Livre'),(5,'Moto','Journaliste moto','Moto',0,'Magazine'),(6,'Culture/Science','Les Inrockuptibles','Le monde des religions',1,'Magazine'),(7,'quete du gras','mams','aventure',1,'Livre');
/*!40000 ALTER TABLE `Document` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Emprunts`
--

DROP TABLE IF EXISTS `Emprunts`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Emprunts` (
  `id_emp` int NOT NULL AUTO_INCREMENT,
  `date_emp` datetime NOT NULL,
  `date_retour` datetime DEFAULT NULL,
  `id_doc` int NOT NULL,
  `id_adherent` int NOT NULL,
  PRIMARY KEY (`id_emp`),
  KEY `id_doc` (`id_doc`),
  KEY `id_adherent` (`id_adherent`),
  CONSTRAINT `Emprunts_ibfk_1` FOREIGN KEY (`id_doc`) REFERENCES `Document` (`id_doc`),
  CONSTRAINT `Emprunts_ibfk_2` FOREIGN KEY (`id_adherent`) REFERENCES `Adherent` (`id_adherent`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Emprunts`
--

LOCK TABLES `Emprunts` WRITE;
/*!40000 ALTER TABLE `Emprunts` DISABLE KEYS */;
INSERT INTO `Emprunts` VALUES (1,'2026-02-25 12:10:00','2026-02-25 12:10:00',1,1),(2,'2026-02-25 12:14:11','2026-02-26 00:00:00',1,1),(3,'2026-02-25 12:14:50','2026-02-26 00:00:00',2,2),(8,'2026-02-25 15:01:06','2026-02-25 15:01:06',3,3),(11,'2026-02-25 23:20:55','2026-02-25 23:32:50',3,1),(12,'2026-02-25 23:47:58','2026-02-26 00:05:52',1,4),(13,'2026-02-25 23:48:28',NULL,5,5),(14,'2026-02-25 23:55:22','2026-02-26 00:06:17',3,1);
/*!40000 ALTER TABLE `Emprunts` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-02-26  0:21:10
