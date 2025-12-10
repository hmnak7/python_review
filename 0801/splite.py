import sqlite3

#데이터베이스 서버(파일)에 접속
conn = sqlite3.connect("python/0801/userinfo.db")

#SQL을 사용하기 위한 객체 생성
cursor = conn.cursor()

#SQL 실행요청
cursor.execute('''
CREATE TABLE IF NOT EXISTS member (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL
)
''')
conn.commit()


# '''
# INSERT INTO member (username, name, email, password)
#     VALUES(?,?,?,?)
# '''
def create_member(username, name, email, password):
    cursor.execute('''
        INSERT INTO member (username, name, email, password)
        VALUES(?, ?, ?, ?)
    ''', (username, name, email, password))
    conn.commit()


create_member("홍길동", "빛돌이", "hong@a.com", "1234")

conn.close()