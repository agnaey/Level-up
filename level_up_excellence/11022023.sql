/*
SQLyog Community v13.0.1 (64 bit)
MySQL - 8.0.33 : Database - level
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`level` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `level`;

/*Table structure for table `auth_group` */

DROP TABLE IF EXISTS `auth_group`;

CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_group` */

/*Table structure for table `auth_group_permissions` */

DROP TABLE IF EXISTS `auth_group_permissions`;

CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_group_permissions` */

/*Table structure for table `auth_permission` */

DROP TABLE IF EXISTS `auth_permission`;

CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=73 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_permission` */

insert  into `auth_permission`(`id`,`name`,`content_type_id`,`codename`) values 
(1,'Can add log entry',1,'add_logentry'),
(2,'Can change log entry',1,'change_logentry'),
(3,'Can delete log entry',1,'delete_logentry'),
(4,'Can view log entry',1,'view_logentry'),
(5,'Can add permission',2,'add_permission'),
(6,'Can change permission',2,'change_permission'),
(7,'Can delete permission',2,'delete_permission'),
(8,'Can view permission',2,'view_permission'),
(9,'Can add group',3,'add_group'),
(10,'Can change group',3,'change_group'),
(11,'Can delete group',3,'delete_group'),
(12,'Can view group',3,'view_group'),
(13,'Can add user',4,'add_user'),
(14,'Can change user',4,'change_user'),
(15,'Can delete user',4,'delete_user'),
(16,'Can view user',4,'view_user'),
(17,'Can add content type',5,'add_contenttype'),
(18,'Can change content type',5,'change_contenttype'),
(19,'Can delete content type',5,'delete_contenttype'),
(20,'Can view content type',5,'view_contenttype'),
(21,'Can add session',6,'add_session'),
(22,'Can change session',6,'change_session'),
(23,'Can delete session',6,'delete_session'),
(24,'Can view session',6,'view_session'),
(25,'Can add hr_table',7,'add_hr_table'),
(26,'Can change hr_table',7,'change_hr_table'),
(27,'Can delete hr_table',7,'delete_hr_table'),
(28,'Can view hr_table',7,'view_hr_table'),
(29,'Can add login_table',8,'add_login_table'),
(30,'Can change login_table',8,'change_login_table'),
(31,'Can delete login_table',8,'delete_login_table'),
(32,'Can view login_table',8,'view_login_table'),
(33,'Can add notification_table',9,'add_notification_table'),
(34,'Can change notification_table',9,'change_notification_table'),
(35,'Can delete notification_table',9,'delete_notification_table'),
(36,'Can view notification_table',9,'view_notification_table'),
(37,'Can add teamember_table',10,'add_teamember_table'),
(38,'Can change teamember_table',10,'change_teamember_table'),
(39,'Can delete teamember_table',10,'delete_teamember_table'),
(40,'Can view teamember_table',10,'view_teamember_table'),
(41,'Can add teamleader_table',11,'add_teamleader_table'),
(42,'Can change teamleader_table',11,'change_teamleader_table'),
(43,'Can delete teamleader_table',11,'delete_teamleader_table'),
(44,'Can view teamleader_table',11,'view_teamleader_table'),
(45,'Can add t l_assign',12,'add_tl_assign'),
(46,'Can change t l_assign',12,'change_tl_assign'),
(47,'Can delete t l_assign',12,'delete_tl_assign'),
(48,'Can view t l_assign',12,'view_tl_assign'),
(49,'Can add work_table',13,'add_work_table'),
(50,'Can change work_table',13,'change_work_table'),
(51,'Can delete work_table',13,'delete_work_table'),
(52,'Can view work_table',13,'view_work_table'),
(53,'Can add t m_assign',14,'add_tm_assign'),
(54,'Can change t m_assign',14,'change_tm_assign'),
(55,'Can delete t m_assign',14,'delete_tm_assign'),
(56,'Can view t m_assign',14,'view_tm_assign'),
(57,'Can add report_table',15,'add_report_table'),
(58,'Can change report_table',15,'change_report_table'),
(59,'Can delete report_table',15,'delete_report_table'),
(60,'Can view report_table',15,'view_report_table'),
(61,'Can add feedback_table',16,'add_feedback_table'),
(62,'Can change feedback_table',16,'change_feedback_table'),
(63,'Can delete feedback_table',16,'delete_feedback_table'),
(64,'Can view feedback_table',16,'view_feedback_table'),
(65,'Can add doubt_table',17,'add_doubt_table'),
(66,'Can change doubt_table',17,'change_doubt_table'),
(67,'Can delete doubt_table',17,'delete_doubt_table'),
(68,'Can view doubt_table',17,'view_doubt_table'),
(69,'Can add complaint_table',18,'add_complaint_table'),
(70,'Can change complaint_table',18,'change_complaint_table'),
(71,'Can delete complaint_table',18,'delete_complaint_table'),
(72,'Can view complaint_table',18,'view_complaint_table');

/*Table structure for table `auth_user` */

DROP TABLE IF EXISTS `auth_user`;

CREATE TABLE `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_user` */

insert  into `auth_user`(`id`,`password`,`last_login`,`is_superuser`,`username`,`first_name`,`last_name`,`email`,`is_staff`,`is_active`,`date_joined`) values 
(1,'pbkdf2_sha256$260000$7eWCj8C1PMjenRWCaJRitX$bYdsDki3Z6Bi9qS1ZwX/rCosWugd2g6JHilci2+YcAU=','2024-02-25 08:42:59.097008',1,'admin','','','admin@gmail.com',1,1,'2024-01-12 10:54:56.448143');

/*Table structure for table `auth_user_groups` */

DROP TABLE IF EXISTS `auth_user_groups`;

CREATE TABLE `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_user_groups` */

/*Table structure for table `auth_user_user_permissions` */

DROP TABLE IF EXISTS `auth_user_user_permissions`;

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `auth_user_user_permissions` */

/*Table structure for table `django_admin_log` */

DROP TABLE IF EXISTS `django_admin_log`;

CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `django_admin_log_chk_1` CHECK ((`action_flag` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_admin_log` */

/*Table structure for table `django_content_type` */

DROP TABLE IF EXISTS `django_content_type`;

CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_content_type` */

insert  into `django_content_type`(`id`,`app_label`,`model`) values 
(1,'admin','logentry'),
(3,'auth','group'),
(2,'auth','permission'),
(4,'auth','user'),
(5,'contenttypes','contenttype'),
(18,'level_up','complaint_table'),
(17,'level_up','doubt_table'),
(16,'level_up','feedback_table'),
(7,'level_up','hr_table'),
(8,'level_up','login_table'),
(9,'level_up','notification_table'),
(15,'level_up','report_table'),
(10,'level_up','teamember_table'),
(11,'level_up','teamleader_table'),
(12,'level_up','tl_assign'),
(14,'level_up','tm_assign'),
(13,'level_up','work_table'),
(6,'sessions','session');

/*Table structure for table `django_migrations` */

DROP TABLE IF EXISTS `django_migrations`;

CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_migrations` */

insert  into `django_migrations`(`id`,`app`,`name`,`applied`) values 
(1,'contenttypes','0001_initial','2024-01-02 06:27:39.351249'),
(2,'auth','0001_initial','2024-01-02 06:27:39.568828'),
(3,'admin','0001_initial','2024-01-02 06:27:39.619669'),
(4,'admin','0002_logentry_remove_auto_add','2024-01-02 06:27:39.625671'),
(5,'admin','0003_logentry_add_action_flag_choices','2024-01-02 06:27:39.631724'),
(6,'contenttypes','0002_remove_content_type_name','2024-01-02 06:27:39.665552'),
(7,'auth','0002_alter_permission_name_max_length','2024-01-02 06:27:39.699981'),
(8,'auth','0003_alter_user_email_max_length','2024-01-02 06:27:39.715242'),
(9,'auth','0004_alter_user_username_opts','2024-01-02 06:27:39.721244'),
(10,'auth','0005_alter_user_last_login_null','2024-01-02 06:27:39.746266'),
(11,'auth','0006_require_contenttypes_0002','2024-01-02 06:27:39.748794'),
(12,'auth','0007_alter_validators_add_error_messages','2024-01-02 06:27:39.754789'),
(13,'auth','0008_alter_user_username_max_length','2024-01-02 06:27:39.779439'),
(14,'auth','0009_alter_user_last_name_max_length','2024-01-02 06:27:39.803564'),
(15,'auth','0010_alter_group_name_max_length','2024-01-02 06:27:39.815709'),
(16,'auth','0011_update_proxy_permissions','2024-01-02 06:27:39.822711'),
(17,'auth','0012_alter_user_first_name_max_length','2024-01-02 06:27:39.846267'),
(18,'level_up','0001_initial','2024-01-02 06:27:40.284359'),
(19,'sessions','0001_initial','2024-01-02 06:27:40.301359'),
(20,'level_up','0002_tl_assign_score','2024-02-22 10:10:38.344678'),
(21,'level_up','0003_auto_20240222_1559','2024-02-22 10:29:25.245353');

/*Table structure for table `django_session` */

DROP TABLE IF EXISTS `django_session`;

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `django_session` */

insert  into `django_session`(`session_key`,`session_data`,`expire_date`) values 
('081l2gjvesf9z8uids62hlen3i09nahq','eyJsaWQiOjMsImV0IjoxLCJycmlkIjoxLCJ3X2lkIjoxfQ:1rKcQI:Z4A_9FVMPHIISJwbDIOOBImX5QnWGj8ZHe5SgC5TLsc','2024-01-16 10:55:02.646889'),
('sm7k9cyfxjxpic4s4z2tb7h5pgw7zm55','.eJxVjkEOgyAURO_C2hBABe2y-56BfP4HtbXSiKaLpncvNC7a7ZuZl3kxC_s22j351U7ETkyy6pc5wJtfSkBXWIbIMS7bOjleKvxIE79E8vP56P4JRkhjXodW9gIUog5KayOJgmmFAG9aRQ24AkmLznVg0KHqsK97AE1SKd8EkaVz-VdXLE3Zdx_s6h9bxs_vb_n-AHKlQUU:1reCDw:T_9QJnbsJC9yHdffBdpptY_26BUnKaXlaeKQi2cHgV0','2024-03-10 10:59:12.738211'),
('x0qzoqlkeu1iyhvgg84ph7yd0i3lwohi','.eJyrVsrJTFGyMtJRKo8HMQx1lDKKYKxyKF1UBGUkQ-nUEjBVAtZrWAsAqA0TMw:1rODqT:rvYdr9xDdVvQFKr08ibS-7M_ha892npHc47aW0b2iqA','2024-01-26 09:28:57.244214');

/*Table structure for table `level_up_complaint_table` */

DROP TABLE IF EXISTS `level_up_complaint_table`;

CREATE TABLE `level_up_complaint_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `complaints` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `reply` varchar(200) NOT NULL,
  `TEAMEMBER_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `level_up_complaint_t_TEAMEMBER_id_97b67bcf_fk_level_up_` (`TEAMEMBER_id`),
  CONSTRAINT `level_up_complaint_t_TEAMEMBER_id_97b67bcf_fk_level_up_` FOREIGN KEY (`TEAMEMBER_id`) REFERENCES `level_up_teamember_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_complaint_table` */

insert  into `level_up_complaint_table`(`id`,`complaints`,`date`,`reply`,`TEAMEMBER_id`) values 
(1,'poor network','2024-01-02','pending',1),
(2,'very hard','2024-01-07','pending',2),
(16,'ff','2024-02-18','waiting',2);

/*Table structure for table `level_up_doubt_table` */

DROP TABLE IF EXISTS `level_up_doubt_table`;

CREATE TABLE `level_up_doubt_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `doubts` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `reply` varchar(200) NOT NULL,
  `TEAMEMBER_id` bigint NOT NULL,
  `TEAMLEADER_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `level_up_doubt_table_TEAMEMBER_id_e0462198_fk_level_up_` (`TEAMEMBER_id`),
  KEY `level_up_doubt_table_TEAMLEADER_id_e72f2c92_fk_level_up_` (`TEAMLEADER_id`),
  CONSTRAINT `level_up_doubt_table_TEAMEMBER_id_e0462198_fk_level_up_` FOREIGN KEY (`TEAMEMBER_id`) REFERENCES `level_up_teamember_table` (`id`),
  CONSTRAINT `level_up_doubt_table_TEAMLEADER_id_e72f2c92_fk_level_up_` FOREIGN KEY (`TEAMLEADER_id`) REFERENCES `level_up_teamleader_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_doubt_table` */

insert  into `level_up_doubt_table`(`id`,`doubts`,`date`,`reply`,`TEAMEMBER_id`,`TEAMLEADER_id`) values 
(1,'dfd','2024-01-09','pending',1,1),
(2,'sda','2024-01-07','pending',2,2);

/*Table structure for table `level_up_feedback_table` */

DROP TABLE IF EXISTS `level_up_feedback_table`;

CREATE TABLE `level_up_feedback_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `feedback` varchar(200) NOT NULL,
  `score` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  `REPORT_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `level_up_feedback_ta_LOGIN_id_96e929d6_fk_level_up_` (`LOGIN_id`),
  KEY `level_up_feedback_ta_REPORT_id_47193105_fk_level_up_` (`REPORT_id`),
  CONSTRAINT `level_up_feedback_ta_LOGIN_id_96e929d6_fk_level_up_` FOREIGN KEY (`LOGIN_id`) REFERENCES `level_up_login_table` (`id`),
  CONSTRAINT `level_up_feedback_ta_REPORT_id_47193105_fk_level_up_` FOREIGN KEY (`REPORT_id`) REFERENCES `level_up_tl_assign` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_feedback_table` */

insert  into `level_up_feedback_table`(`id`,`feedback`,`score`,`date`,`LOGIN_id`,`REPORT_id`) values 
(1,'dfs','df','2024-01-02',2,1),
(2,'sda','sda','2024-01-07',3,2);

/*Table structure for table `level_up_hr_table` */

DROP TABLE IF EXISTS `level_up_hr_table`;

CREATE TABLE `level_up_hr_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `first_name` varchar(200) NOT NULL,
  `last_name` varchar(200) NOT NULL,
  `gender` varchar(200) NOT NULL,
  `place` varchar(200) NOT NULL,
  `post` varchar(200) NOT NULL,
  `pin` varchar(200) NOT NULL,
  `email` varchar(200) NOT NULL,
  `phone` bigint NOT NULL,
  `profile` varchar(100) NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `level_up_hr_table_LOGIN_id_d149432a_fk_level_up_login_table_id` (`LOGIN_id`),
  CONSTRAINT `level_up_hr_table_LOGIN_id_d149432a_fk_level_up_login_table_id` FOREIGN KEY (`LOGIN_id`) REFERENCES `level_up_login_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_hr_table` */

insert  into `level_up_hr_table`(`id`,`first_name`,`last_name`,`gender`,`place`,`post`,`pin`,`email`,`phone`,`profile`,`LOGIN_id`) values 
(1,'Krishnendu','Prakash','female','Perambra','Chenoli','678568','krish@gmail.com',7886657765,'Screenshot 2023-12-10 101444_AS7KYPe.png',2),
(2,'Agnaey ','Viswanath','male','Puthoor','East','342465','agney@gmail.com',8942345876,'Screenshot 2023-12-10 101348_MBI1YIX.png',9);

/*Table structure for table `level_up_login_table` */

DROP TABLE IF EXISTS `level_up_login_table`;

CREATE TABLE `level_up_login_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `username` varchar(60) NOT NULL,
  `password` varchar(60) NOT NULL,
  `type` varchar(60) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_login_table` */

insert  into `level_up_login_table`(`id`,`username`,`password`,`type`) values 
(1,'admin','admin','admin'),
(2,'hr','1234','hr'),
(3,'tl','123','tl'),
(4,'111','111','tm'),
(5,'tm','12345','tm'),
(6,'dfs','sdf','tm'),
(7,'sdfs','sdfs','tl'),
(8,'sewrf','efw','tl'),
(9,'dsfs','sdf','hr'),
(10,'dfsd','asda','tl'),
(11,'fdfsdf','sdfsdf','tl'),
(12,'team','team','teammember');

/*Table structure for table `level_up_notification_table` */

DROP TABLE IF EXISTS `level_up_notification_table`;

CREATE TABLE `level_up_notification_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `notification` varchar(200) NOT NULL,
  `date` date NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_notification_table` */

insert  into `level_up_notification_table`(`id`,`notification`,`date`) values 
(2,'work','2024-01-07'),
(4,'work hard','2024-02-14'),
(5,'keep working','2024-02-14');

/*Table structure for table `level_up_report_table` */

DROP TABLE IF EXISTS `level_up_report_table`;

CREATE TABLE `level_up_report_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `report` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `WORK_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `level_up_report_table_WORK_id_ddf70263_fk_level_up_work_table_id` (`WORK_id`),
  CONSTRAINT `level_up_report_table_WORK_id_ddf70263_fk_level_up_work_table_id` FOREIGN KEY (`WORK_id`) REFERENCES `level_up_work_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_report_table` */

insert  into `level_up_report_table`(`id`,`report`,`date`,`WORK_id`) values 
(2,'Screenshot 2023-08-07 205711_FMmdzmM.png','2024-01-02',1),
(3,'Screenshot 2023-08-07 205711_0I6Ntu5.png','2024-01-07',1),
(4,'Screenshot 2023-08-07 205711_7JiDFBM.png','2024-02-15',2);

/*Table structure for table `level_up_teamember_table` */

DROP TABLE IF EXISTS `level_up_teamember_table`;

CREATE TABLE `level_up_teamember_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `firstname` varchar(200) NOT NULL,
  `lastname` varchar(200) NOT NULL,
  `gender` varchar(200) NOT NULL,
  `place` varchar(200) NOT NULL,
  `post` varchar(200) NOT NULL,
  `pin` varchar(200) NOT NULL,
  `email` varchar(200) NOT NULL,
  `phone` bigint NOT NULL,
  `photo` varchar(100) NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  `TEAMLEADER_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `level_up_teamember_t_TEAMLEADER_id_9bd5cbd8_fk_level_up_` (`TEAMLEADER_id`),
  KEY `level_up_teamember_t_LOGIN_id_a0866176_fk_level_up_` (`LOGIN_id`),
  CONSTRAINT `level_up_teamember_t_LOGIN_id_a0866176_fk_level_up_` FOREIGN KEY (`LOGIN_id`) REFERENCES `level_up_login_table` (`id`),
  CONSTRAINT `level_up_teamember_t_TEAMLEADER_id_9bd5cbd8_fk_level_up_` FOREIGN KEY (`TEAMLEADER_id`) REFERENCES `level_up_teamleader_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_teamember_table` */

insert  into `level_up_teamember_table`(`id`,`firstname`,`lastname`,`gender`,`place`,`post`,`pin`,`email`,`phone`,`photo`,`LOGIN_id`,`TEAMLEADER_id`) values 
(1,'Akshay ','Kumar','male','puthoor','kunil','632253','akshy@gmail',8976546786,'Screenshot 2023-08-07 205711_W5DVLhn.png',4,1),
(2,'sreeraj','babu','male','paythomg','kalachi','634237','sreeraj@jdfs',8942343456,'Screenshot 2023-12-10 101503_gI0QwmS.png',5,2);

/*Table structure for table `level_up_teamleader_table` */

DROP TABLE IF EXISTS `level_up_teamleader_table`;

CREATE TABLE `level_up_teamleader_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `firstname` varchar(200) NOT NULL,
  `lastname` varchar(200) NOT NULL,
  `gender` varchar(200) NOT NULL,
  `place` varchar(200) NOT NULL,
  `post` varchar(200) NOT NULL,
  `pin` varchar(200) NOT NULL,
  `email` varchar(200) NOT NULL,
  `phone` bigint NOT NULL,
  `photo` varchar(100) NOT NULL,
  `HR_id` bigint NOT NULL,
  `LOGIN_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `level_up_teamleader_table_HR_id_788fa839_fk_level_up_hr_table_id` (`HR_id`),
  KEY `level_up_teamleader__LOGIN_id_bb9caf34_fk_level_up_` (`LOGIN_id`),
  CONSTRAINT `level_up_teamleader__LOGIN_id_bb9caf34_fk_level_up_` FOREIGN KEY (`LOGIN_id`) REFERENCES `level_up_login_table` (`id`),
  CONSTRAINT `level_up_teamleader_table_HR_id_788fa839_fk_level_up_hr_table_id` FOREIGN KEY (`HR_id`) REFERENCES `level_up_hr_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_teamleader_table` */

insert  into `level_up_teamleader_table`(`id`,`firstname`,`lastname`,`gender`,`place`,`post`,`pin`,`email`,`phone`,`photo`,`HR_id`,`LOGIN_id`) values 
(1,'Hrithu','parna','female','Nadapuram','Kallachi','678798','hrithu@gmail.com',8643567933,'Screenshot 2023-12-10 101427_6PM06eI.png',1,3),
(2,'Syiad','Khan','male','Vadakra','Arakal','678769','syad@gmail.com',8943816789,'Screenshot 2023-12-10 101503_HgTSfwb.png',1,7),
(3,'Yadhu','Krishna','male','Perambra','Chenoli','678769','ydh@gmail',9873458767,'Screenshot 2023-08-07 205711_nGpFFhd.png',1,10);

/*Table structure for table `level_up_tl_assign` */

DROP TABLE IF EXISTS `level_up_tl_assign`;

CREATE TABLE `level_up_tl_assign` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `date` date NOT NULL,
  `completion_date` varchar(200) NOT NULL,
  `status` varchar(200) NOT NULL,
  `report` varchar(200) NOT NULL,
  `TEAMLEADER_id` bigint NOT NULL,
  `WORK_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `level_up_tl_assign_WORK_id_8532dead_fk_level_up_work_table_id` (`WORK_id`),
  KEY `level_up_tl_assign_TEAMLEADER_id_f9a06189_fk_level_up_` (`TEAMLEADER_id`),
  CONSTRAINT `level_up_tl_assign_TEAMLEADER_id_f9a06189_fk_level_up_` FOREIGN KEY (`TEAMLEADER_id`) REFERENCES `level_up_teamleader_table` (`id`),
  CONSTRAINT `level_up_tl_assign_WORK_id_8532dead_fk_level_up_work_table_id` FOREIGN KEY (`WORK_id`) REFERENCES `level_up_work_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_tl_assign` */

insert  into `level_up_tl_assign`(`id`,`date`,`completion_date`,`status`,`report`,`TEAMLEADER_id`,`WORK_id`) values 
(1,'2024-01-02','3-4-2023','fdf','pending',1,1),
(2,'2024-01-07','4-3-2024','good','finished',2,2),
(3,'2024-01-10','2024-01-10','pending','pending',1,1),
(7,'2024-02-13','0','assigned','rlfknoidjpeiov vrevojrepvk',1,3);

/*Table structure for table `level_up_tm_assign` */

DROP TABLE IF EXISTS `level_up_tm_assign`;

CREATE TABLE `level_up_tm_assign` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `work` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `completion_date` varchar(200) NOT NULL,
  `status` varchar(200) NOT NULL,
  `report` varchar(200) NOT NULL,
  `ASSIGNTL_id` bigint NOT NULL,
  `TEAMEMBER_id` bigint NOT NULL,
  `score` double NOT NULL,
  PRIMARY KEY (`id`),
  KEY `level_up_tm_assign_ASSIGNTL_id_1d598f38_fk_level_up_tl_assign_id` (`ASSIGNTL_id`),
  KEY `level_up_tm_assign_TEAMEMBER_id_5e1d50a9_fk_level_up_` (`TEAMEMBER_id`),
  CONSTRAINT `level_up_tm_assign_ASSIGNTL_id_1d598f38_fk_level_up_tl_assign_id` FOREIGN KEY (`ASSIGNTL_id`) REFERENCES `level_up_tl_assign` (`id`),
  CONSTRAINT `level_up_tm_assign_TEAMEMBER_id_5e1d50a9_fk_level_up_` FOREIGN KEY (`TEAMEMBER_id`) REFERENCES `level_up_teamember_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_tm_assign` */

insert  into `level_up_tm_assign`(`id`,`work`,`date`,`completion_date`,`status`,`report`,`ASSIGNTL_id`,`TEAMEMBER_id`,`score`) values 
(1,'sad','2024-01-02','2-3-2023','completed','pending',2,2,0),
(2,'coding','2024-01-07','2-3-2024','finished','pending',2,2,0),
(5,'programing','2024-02-15','2024-02-20','pending','good work keep it up',1,1,4.6),
(6,'coding','2024-02-18','2024-02-20','pending','pending',1,1,2.52),
(7,'coding','2024-02-18','2024-02-21','pending','pending',1,1,0),
(8,'jjj','2024-02-18','2024-02-13','pending','pending',2,1,0),
(9,'designing','2024-02-18','2024-02-20','pending','pending',2,1,0),
(10,'designing','2024-02-18','2024-02-20','pending','need to improve',1,2,2.96),
(11,'designing','2024-02-18','2024-02-14','pending','pending',1,1,0),
(12,'codind','2024-02-22','2024-02-28','pending','pending',2,2,0),
(13,'designing','2024-02-25','2024-02-27','pending','pending',2,2,0);

/*Table structure for table `level_up_work_table` */

DROP TABLE IF EXISTS `level_up_work_table`;

CREATE TABLE `level_up_work_table` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `work` varchar(200) NOT NULL,
  `details` varchar(200) NOT NULL,
  `status` varchar(200) NOT NULL,
  `date` date NOT NULL,
  `HR_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  KEY `level_up_work_table_HR_id_1ffafa2c_fk_level_up_hr_table_id` (`HR_id`),
  CONSTRAINT `level_up_work_table_HR_id_1ffafa2c_fk_level_up_hr_table_id` FOREIGN KEY (`HR_id`) REFERENCES `level_up_hr_table` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

/*Data for the table `level_up_work_table` */

insert  into `level_up_work_table`(`id`,`work`,`details`,`status`,`date`,`HR_id`) values 
(1,'java','codind','pending','2024-01-02',1),
(2,'ANDROID','programing','finished','2024-01-07',2),
(3,'project','hjhj\r\n','pending','2024-02-13',1);

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
