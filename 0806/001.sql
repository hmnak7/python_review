CREATE USER 'hong'@'localhost' IDENTIFIED BY '1234'
CREATE USER 'hong'@'%' IDENTIFIED BY '1234'

ALTER USER 'root'@'localhost' IDENTIFIED BY '1234';

CREATE USER 'hong'@'localhost' IDENTIFIED WITH mysql_native_password BY '1234';

GRANT ALL PRIVILEGES ON samsungedu.* TO 'hong'@'localhost'
GRANT ALL PRIVILEGES ON samsungedu.* TO 'hong'@'%'

CREATE TABLE `info` (
  `idx` INT(10) UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
  `name` VARCHAR(100) DEFAULT NULL,
  `age` INT(11) DEFAULT NULL,
  `email` VARCHAR(200) DEFAULT NULL
) ENGINE=MYISAM AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci

INSERT INTO info (`name`, `age`, `email`) VALUES ('홍길동', 20, '1234')
INSERT INTO info (`name`, `age`, `email`) VALUES ('홍길동', 20, PASSWORD('1234'))

FLUSH PRIVILEGES;