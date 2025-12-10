import mysql.connector
from datetime import datetime

def connect_db():
    conn = mysql.connector.connect(
        user='hong', 
        password='1234', 
        host='localhost', 
        database='samsungedu',
        port=3307,
        charset='utf8mb4', 
        collation='utf8mb4_general_ci'
    )
    cursor = conn.cursor()
    return conn, cursor 

def close_db(conn, cursor):
    cursor.close()
    conn.close()

def create_table():
    conn, cursor = connect_db()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS `events` (
        `id` int PRIMARY KEY AUTO_INCREMENT,
        `event_name` varchar(255) NOT NULL,
        `event_date` datetime NOT NULL
        ) DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
    """)
    conn.commit()
    close_db(conn, cursor)

def load_events():
    conn, cursor = connect_db()
    cursor.execute("SELECT id, event_name, event_date FROM events")
    datas = cursor.fetchall()
    close_db(conn, cursor)
    return datas

def load_remain_events():
    conn, cursor = connect_db()
    now = datetime.now()
    cursor.execute("SELECT id, event_name, event_date FROM events where event_date >= %s", (now,))
    datas = cursor.fetchall()
    close_db(conn, cursor)
    return datas

def save_event(event_name, event_date):
    conn, cursor = connect_db()
    cursor.execute("INSERT INTO events (event_name, event_date) VALUES (%s, %s)", (event_name, event_date))
    conn.commit()
    close_db(conn, cursor)

def modify_event(new_name, new_date, id_to_modify):
    conn, cursor = connect_db()
    cursor.execute("UPDATE events SET event_name = %s, event_date = %s WHERE id = %s", (new_name, new_date, id_to_modify))
    conn.commit()
    close_db(conn, cursor)

def delete_event(id_to_delete):
    conn, cursor = connect_db()
    cursor.execute("DELETE FROM events WHERE id = %s", (id_to_delete,))
    conn.commit()
    close_db(conn, cursor)