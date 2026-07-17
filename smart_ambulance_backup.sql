/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.19  Distrib 10.5.29-MariaDB, for Linux (x86_64)
--
-- Host: smartambulance-db.cpk0uw206xyh.ap-south-1.rds.amazonaws.com    Database: smart_ambulance
-- ------------------------------------------------------
-- Server version	8.4.9

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `bookings`
--

DROP TABLE IF EXISTS `bookings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `bookings` (
  `id` int NOT NULL AUTO_INCREMENT,
  `patient_name` varchar(100) DEFAULT NULL,
  `mobile` varchar(15) DEFAULT NULL,
  `pickup_location` varchar(255) DEFAULT NULL,
  `emergency_type` varchar(100) DEFAULT NULL,
  `status` varchar(50) DEFAULT 'Pending',
  `booking_time` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `otp` varchar(6) DEFAULT NULL,
  `otp_expiry` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `bookings`
--

LOCK TABLES `bookings` WRITE;
/*!40000 ALTER TABLE `bookings` DISABLE KEYS */;
INSERT INTO `bookings` VALUES (1,'rishi patil','9877367745','Thane','Accident','On The Way','2026-07-11 11:33:39',NULL,NULL),(2,'rajesh sharma','9857737289','kalyan','Accident','On The Way','2026-07-11 12:35:04',NULL,NULL),(3,'rajesh sharma','7420990778','Bhiwandi','Heart Attack','On The Way','2026-07-11 17:53:11','280931','2026-07-11 18:04:02'),(4,'Sita Rajesh Deshmukh','9882883884','Bandra','Pregnancy Emergency','On The Way','2026-07-12 08:13:39',NULL,NULL),(5,'Anjali Malhotra','9988776654','Thane','Accident','On The Way','2026-07-12 09:53:19',NULL,NULL),(6,'Chandankumar Ray','9987521977','temghar nearby watersupply bhiwandi thane maharashtra','General Emergency','On The Way','2026-07-12 10:18:12','851972','2026-07-14 05:19:02'),(7,'djhchsd','2395802450','skndvjsdnjk vcxkn ','General Emergency','On The Way','2026-07-12 11:19:06','718811','2026-07-14 01:38:47'),(8,'mahes ','9887766555','kayan','Heart Attack','On The Way','2026-07-12 14:13:24',NULL,NULL),(9,'manu','8928363244','kalayan','General Emergency','On The Way','2026-07-12 17:55:13','333436','2026-07-13 04:27:35'),(10,'manuhg','7420990778','pune','Accident','On The Way','2026-07-12 18:29:49','804134','2026-07-14 05:27:07'),(11,'mayur','9372783566','pakistan','Heart Attack','On The Way','2026-07-13 05:09:27','582333','2026-07-13 05:14:42'),(12,'arbaz','8928363244','raoji nagar kalyan road  bhiwandi 421302','Accident','On The Way','2026-07-13 09:05:07','101991','2026-07-14 05:26:29'),(13,'priyam ','9004586524','kalyan','General Emergency','Pending','2026-07-14 05:31:09','194454','2026-07-14 07:40:33'),(14,'priyam ','9004586524','kalyan','Heart Attack','On The Way','2026-07-14 08:34:28','188414','2026-07-14 08:39:58'),(15,'kabir singh','9868800606','bandra east','Accident','On The Way','2026-07-17 18:34:42','363844','2026-07-17 18:40:44');
/*!40000 ALTER TABLE `bookings` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-07-17 19:13:20
