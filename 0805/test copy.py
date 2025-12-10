import mysql.connector
import datetime
from datetime import datetime
import os

# conn = mysql.connector.connect(user='hong', password='1234', host='localhost', database='db0804', port=3306, charset='utf8mb4', collation='utf8mb4_general_ci')

# config = {
    
#     'user': 'hong',
#     'password': '1234',
#     'host': 'localhost',
#     'database': 'db0804',
#     'port': 3306,
#     'charset': 'utf8mb4',
#     'collation': 'utf8mb4_general_ci'
# }
# conn = mysql.connector.connect(**config)

def clear_screen():
    os.system('cls')if os.name == 'nt' else os.system('clear')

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
    config = {
    'user': 'hong',
    'password': '1234',
    'host': 'localhost',
    'database': 'db0804',
    'port': 3306,
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_general_ci'
    }
    return mysql.connector.connect(**config)

def main():
    while True:
        clear_screen()
        print("\n일정 관리 프로그램")
        print("1. 일정 추가")
        print("2. 모든 일정 보기")
        print("4. 종료")

        choice = input("원하는 직업을 선택하세요 (1~4)")

        if choice == '1':
            name = input("일정은: ")
            ed = input("날짜(YYYY-MM-DD HH:MM):")
            edate = datetime.strptime(ed,'%Y-%m-%d %H:%M')
            add_event(name, edate)
        elif choice == '2':
            show_events()
        elif choice == '4':
            break
        print("-"*100)
        input("계속하려면 아무키나 누르세요.")

if __name__ == "__main__":
    main()