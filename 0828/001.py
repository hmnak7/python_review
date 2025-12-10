import mysql.connector

connection = mysql.connector.connect(
    host='192.168.0.196',
    user='root',
    password='1234',
    database='mydb',
    charset='utf8mb4',
    collation='utf8mb4_unicode_ci'
)

cursor = connection. cursor(dictionary=True ) # 딕셔너리 항목을 가진 리스트
# cursor = connection. cursor()               # 튜플 항목을 가진 리스트

sql = '''
SELECT *, (p_score+m_score+f_score+h_score) AS total FROM score 
WHERE dept='컴퓨터공학과' AND (p_score+m_score+f_score+h_score) >= 85
ORDER BY total DESC 
'''


cursor.execute(sql)

data = cursor.fetchall()

cursor.close()
connection. close()

print(data)