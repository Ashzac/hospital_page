-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: healthcare
-- ------------------------------------------------------
-- Server version	8.0.46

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
-- Current Database: `healthcare`
--

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `healthcare` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `healthcare`;

--
-- Table structure for table `hospital_comments`
--

DROP TABLE IF EXISTS `hospital_comments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `hospital_comments` (
  `comment_id` int NOT NULL AUTO_INCREMENT,
  `hospital_id` int NOT NULL,
  `comment` text NOT NULL,
  PRIMARY KEY (`comment_id`),
  KEY `hospital_id` (`hospital_id`),
  CONSTRAINT `hospital_comments_ibfk_1` FOREIGN KEY (`hospital_id`) REFERENCES `hospitals` (`hospital_id`),
  CONSTRAINT `hospital_comments_ibfk_2` FOREIGN KEY (`hospital_id`) REFERENCES `hospitals` (`hospital_id`)
) ENGINE=InnoDB AUTO_INCREMENT=52 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `hospital_comments`
--

LOCK TABLES `hospital_comments` WRITE;
/*!40000 ALTER TABLE `hospital_comments` DISABLE KEYS */;
INSERT INTO `hospital_comments` VALUES (1,1,'Excellent cardiology team and very clean wards.'),(2,1,'Doctors explained everything patiently, truly grateful.'),(3,1,'Slightly crowded at the pharmacy, but overall great care.'),(4,2,'Terrible waiting time at reception, staff was very rude.'),(5,2,'Billing took three hours with zero clarity.'),(6,2,'Doctor was decent, though the management is frustrating.'),(7,3,'Average experience, nothing extraordinary.'),(8,3,'Wait time was not bad at all for a Monday morning.'),(9,3,'Clean rooms and standard diagnostic facilities.'),(10,4,'Amazing nephrology unit, nurses are super attentive and kind!'),(11,4,'Fast emergency response and modern equipment.'),(12,4,'Best hospital experience we have had in Malappuram.'),(13,5,'Very poorly maintained washrooms and noisy corridors.'),(14,5,'Overpriced tests and careless attitude from front desk.'),(15,5,'Would not recommend unless there is no other choice.'),(16,6,'Peaceful environment and helpful nursing staff.'),(17,6,'Doctors are very knowledgeable and compassionate.'),(18,7,'World-class cardiac care! Saved my father\'s life.'),(19,7,'Highly efficient ICU and very supportive doctors.'),(20,7,'Parking is a bit tight, but medical service is top-notch.'),(21,8,'Misdiagnosed initially and wasted two days.'),(22,8,'Long delays for endoscopy reports, very disappointing.'),(23,8,'Doctor was polite, which was the only good part.'),(24,9,'Good pulmonology consultation, very affordable.'),(25,9,'Staff was welcoming and guided us through every step.'),(26,10,'Very organized outpatient department and friendly doctors.'),(27,10,'Lab results arrived right on time, great service!'),(28,10,'Neat, hygienic, and well-managed facility.'),(29,11,'Dialysis center is spotless and staff is super caring.'),(30,11,'A bit expensive, but worth it for the quality of treatment.'),(31,11,'Zero confusion at discharge, smooth process.'),(32,12,'Reliable emergency care and attentive doctors.'),(33,12,'Consultation was quick and the pharmacy had all medicines.'),(34,13,'Worst experience ever, nobody answers the inquiry desk.'),(35,13,'AC was broken in the waiting area and staff ignored complaints.'),(36,14,'Outstanding multi-specialty hospital with brilliant specialists!'),(37,14,'Very impressed by the cleanliness and polite security staff.'),(38,14,'Quick scanning and accurate diagnosis.'),(39,15,'Routine checkup went smoothly.'),(40,15,'Not bad, though token numbers move slowly after lunch.'),(41,16,'Lifesaver in the high range! Very dedicated doctors.'),(42,16,'Limited advanced machines, but staff tries their absolute best.'),(43,17,'Top-tier doctors and very transparent billing.'),(44,17,'Nurses checked on us regularly, felt very safe here.'),(45,17,'Highly recommended for neurology consultations.'),(46,18,'Rude nursing staff at night shift and dirty bedsheets.'),(47,18,'Never going back to this place again.'),(48,19,'Friendly local hospital with reasonable fees.'),(49,19,'Doctor listened carefully and did not prescribe unnecessary tests.'),(50,20,'Decent facility for basic consultations.'),(51,20,'Waiting lounge is cramped, but the doctors are good.');
/*!40000 ALTER TABLE `hospital_comments` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `hospital_specialities`
--

DROP TABLE IF EXISTS `hospital_specialities`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `hospital_specialities` (
  `hospital_id` int NOT NULL,
  `speciality_id` int NOT NULL,
  PRIMARY KEY (`hospital_id`,`speciality_id`),
  KEY `speciality_id` (`speciality_id`),
  CONSTRAINT `hospital_specialities_ibfk_1` FOREIGN KEY (`hospital_id`) REFERENCES `hospitals` (`hospital_id`),
  CONSTRAINT `hospital_specialities_ibfk_2` FOREIGN KEY (`speciality_id`) REFERENCES `specialities` (`speciality_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `hospital_specialities`
--

LOCK TABLES `hospital_specialities` WRITE;
/*!40000 ALTER TABLE `hospital_specialities` DISABLE KEYS */;
INSERT INTO `hospital_specialities` VALUES (1,1),(2,1),(6,1),(7,1),(12,1),(14,1),(15,1),(17,1),(19,1),(1,2),(2,2),(3,2),(4,2),(5,2),(6,2),(10,2),(12,2),(14,2),(16,2),(17,2),(1,8),(9,8),(13,8),(15,8),(16,8),(18,8),(20,8),(3,14),(4,14),(8,14),(14,14),(18,14),(19,14),(4,16),(10,16),(11,16),(13,16),(17,16),(20,16);
/*!40000 ALTER TABLE `hospital_specialities` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `hospitals`
--

DROP TABLE IF EXISTS `hospitals`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `hospitals` (
  `hospital_id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `district` varchar(50) NOT NULL,
  `latitude` decimal(9,6) NOT NULL,
  `longitude` decimal(9,6) NOT NULL,
  `staff` int DEFAULT NULL,
  PRIMARY KEY (`hospital_id`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `hospitals`
--

LOCK TABLES `hospitals` WRITE;
/*!40000 ALTER TABLE `hospitals` DISABLE KEYS */;
INSERT INTO `hospitals` VALUES (1,'hospital_A','Alappuzha',9.498100,76.338800,180),(2,'hospital_B','Kannur',11.874500,75.370400,210),(3,'hospital_C','Kollam',8.893200,76.614100,160),(4,'hospital_D','Malappuram',11.073200,76.074000,240),(5,'hospital_E','Malappuram',11.120000,76.120000,95),(6,'hospital_F','Pathanamthitta',9.264800,76.787000,140),(7,'hospital_G','Thiruvananthapuram',8.524100,76.936600,300),(8,'hospital_H','Thiruvananthapuram',8.558000,76.881000,175),(9,'hospital_I','Wayanad',11.685400,76.132000,110),(10,'hospital_J','Thrissur',10.527600,76.214400,225),(11,'hospital_K','Ernakulam',9.981600,76.299900,280),(12,'hospital_L','Kasaragod',12.499600,74.986900,195),(13,'hospital_M','Kanhangad',12.331500,75.091500,130),(14,'hospital_N','Kozhikode',11.258800,75.780400,310),(15,'hospital_O','Palakkad',10.786700,76.654800,205),(16,'hospital_P','Idukki',9.849700,76.972000,120),(17,'hospital_Q','Kottayam',9.591600,76.522200,265),(18,'hospital_R','Kayamkulam',9.174800,76.501300,150),(19,'hospital_S','Parassala',8.338900,77.151100,135),(20,'hospital_T','Payyanur',12.096800,75.203600,145);
/*!40000 ALTER TABLE `hospitals` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `specialities`
--

DROP TABLE IF EXISTS `specialities`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `specialities` (
  `speciality_id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(50) NOT NULL,
  PRIMARY KEY (`speciality_id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB AUTO_INCREMENT=86 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `specialities`
--

LOCK TABLES `specialities` WRITE;
/*!40000 ALTER TABLE `specialities` DISABLE KEYS */;
INSERT INTO `specialities` VALUES (1,'Cardiology'),(14,'Gastroenterology'),(16,'Nephrology'),(2,'Neurology'),(3,'Orthopaedics'),(8,'Pulmonology');
/*!40000 ALTER TABLE `specialities` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user` (
  `user_id` char(10) NOT NULL,
  `name` varchar(50) NOT NULL,
  `email_id` varchar(50) DEFAULT NULL,
  `phone` varchar(15) DEFAULT NULL,
  PRIMARY KEY (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user`
--

LOCK TABLES `user` WRITE;
/*!40000 ALTER TABLE `user` DISABLE KEYS */;
/*!40000 ALTER TABLE `user` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-26 21:39:19
