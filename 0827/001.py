import pandas as pd
import mysql.connector

df = pd.read_excel ('python/0827/file.xlsx')

'''
CREATE TABLE IF NOT EXISTS `score` (
    `idx` INT(10) UNSIGNED NOT NULL AUTO_INCREMENT,
    `name` VARCHAR(50) NULL DEFAULT NULL COLLATE 'utf8mb4_general_ci',
    `dept` VARCHAR(50) NULL DEFAULT NULL COLLATE 'utf8mb4_general_ci',
    `p_score` TINYINT(4) NULL DEFAULT '0',
    `m_score` TINYINT(4) NULL DEFAULT '0',
    `f_score` TINYINT(4) NULL DEFAULT '0',
    `h_score` TINYINT(4) NULL DEFAULT '0',
    PRIMARY KEY (`idx`)
)
'''

for i, row in df.iterrows():
    print(tuple(row))

conn = mysql.connector.connect(
    host="192.168.0.109",       # DB 서버 주소
    user="root",            # 사용자명
    password="1234",        # 비밀번호
    database="mydb",      # 사용할 DB명
    charset="utf8mb4",
    collation = "utf8mb4_general_ci"
)

cursor = conn.cursor()

# 3. INSERT 쿼리 준비
insert_query = """
INSERT INTO score (name, dept, p_score, m_score, f_score, h_score)
VALUES (%s, %s, %s, %s, %s, %s)
"""

for i, row in df.iterrows():
    if i == 0: continue
    cursor.execute(insert_query, tuple(row[1:]))

# 5. 저장 후 연결 닫기
conn.commit()
cursor.close()
conn.close()