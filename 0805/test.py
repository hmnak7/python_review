import mysql.connector
import datetime

conn = mysql.connector.connect(user='hong', password='1234', host='localhost', database='db0804', port=3306, charset='utf8mb4', collation='utf8mb4_general_ci')

config = {
    'user': 'hong',
    'password': '1234',
    'host': 'localhost',
    'database': 'db0804',
    'port': 3306,
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_general_ci'
}
conn = mysql.connector.connect(**config)

def add_event(name, edate):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO events (name, event_date) VALUES (%s, %s)", (name, edate))
        conn.commit()

def load_events():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name, event_date FROM events ORDER BY event_date")
        return cursor.fetchall()
    
def show_events():
    events = load_events()
    if not events:
        print("일정이 없습니다.")
        return

    print("\n[모든 일정]")
    for event_name, event_date in events:
        if isinstance(event_date, str):
            event_date = datetime.strptime(event_date, '%Y-%m-%d %H:%M:%S')
        print(f"- {event_name} : {event_date.strftime('%Y년 %m월 %d일 %H시 %M분')}")

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="schedule_db"
    )
