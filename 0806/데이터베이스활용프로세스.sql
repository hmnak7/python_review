/*1) 데이터베이스 생성*/
 # sampledb
 
/*2) 사용자 생성*/
 # 사용자: 'kim'@'localhost'
 # 비밀번호: 1234

 # MySQL에서 실행시
CREATE USER 'kim'@'localhost' IDENTIFIED WITH mysql_native_password BY '1234';
 # mariaDB에서 실행시
ALTER USER 'root'@'localhost' IDENTIFIED BY '1234';
CREATE USER 'kim'@'localhost' IDENTIFIED BY '1234';
CREATE USER 'kim'@'*' IDENTIFIED BY '1234';

 # 사용자 삭제
DROP USER 'kim'@'localhost';

/*3) 특정사용자에게 특정 데이터베이스 사용권한 주기*/
GRANT ALL PRIVILEGES ON sampledb.* TO 'kim'@'localhost';
GRANT ALL PRIVILEGES ON samsungedu.* TO 'kim'@'localhost';

GRANT ALL PRIVILEGES ON sampledb.* TO 'kim'@'%';
GRANT ALL PRIVILEGES ON samsungedu.* TO 'kim'@'%';

/*4) 테이블 생성*/
 # 데이터베이스를 반드시 선택한 후에
CREATE TABLE IF NOT EXISTS `events` (
   `id` INT PRIMARY KEY AUTO_INCREMENT,
   `event_name` VARCHAR(255) NOT NULL,
   `eachvent_date` DATETIME NOT NULL
) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci

 # 테이블 삭제
DROP TABLE `events`

/*최종 반영*/
FLUSH PRIVILEGES;

/*사용자 권한 정보 확인 */
SHOW GRANTS FOR 'kim'@'localhost';