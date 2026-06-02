CREATE DATABASE IF NOT EXISTS `my_site`;
USE `my_site`;

CREATE TABLE IF NOT EXISTS `member` (
  `idx` int(10) NOT NULL AUTO_INCREMENT,
  `mem_id` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `mem_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `mem_passwd` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `res_day` timestamp NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  PRIMARY KEY (`idx`)
);

create table if not exists 'board'(
  'idx' int(10) NOT NULL AUTO_INCREMENT,
  'b_num' int NOT NULL,
  'mem_name' varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  'title' varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  'contents' text COLLATE utf8mb4_unicode_ci NOT NULL,
  'name_orig' varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  'name_save' varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  'inquiry' int NOT NULL,
  'time_stamp' timestamp NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  PRIMARY KEY (`idx`)
);

CREATE TABLE IF NOT EXISTS `file` (
  `idx` int(10) NOT NULL AUTO_INCREMENT,
  `f_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `f_obc_name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `f_user` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `f_obc` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `f_day` timestamp NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  PRIMARY KEY (`idx`)
);