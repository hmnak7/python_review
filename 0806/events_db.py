from datetime import datetime
import os
import mysql.connector

events = []
now = datetime.now().strftime('%Y-%m-%d %H:%M')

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

def clear_screen():
    os.system('cls' if os.name=='nt' else 'clear')

def load_event():   
    conn, cursor = connect_db()
    cursor.execute("SELECT event_name, event_date FROM events")
    for event_name, event_date in cursor.fetchall():
        event_date = event_date.strftime('%Y-%m-%d %H:%M')
        events.append([event_name, event_date])
    close_db(conn, cursor)

def save_event(event_name, event_date):
    conn, cursor = connect_db()
    cursor.execute("INSERT INTO events (event_name, event_date) VALUES (%s, %s)", (event_name, event_date))
    conn.commit()
    close_db(conn, cursor)

def add_event(name, edate):
    edate2 = edate.strftime('%Y-%m-%d %H:%M')
    events.append([name, edate2])
    save_event()

def show_events():
    if not events:
        print("일정이 없습니다.")
        return

    print("\n[모든 일정]")
    for event_name, event_date in events:
        print(f"- {event_name} : {datetime.strptime(event_date,'%Y-%m-%d %H:%M').strftime('%Y년 %m월 %d일 %H시 %M분')}")

def remain_events():
    if not events:
        print("일정이 없습니다.")
        return

    print("\n[남은 일정]")
    for event_name, event_date in events:
        if now <= event_date:
            print(f"- {event_name} : {datetime.strptime(event_date,'%Y-%m-%d %H:%M').strftime('%Y년 %m월 %d일 %H시 %M분')}")

def main():
    load_event()
    while True:
        clear_screen()
        print("\n일정 관리 프로그램")
        print("1. 일정 추가")
        print("2. 모든 일정")
        print("3. 남은 일정")
        print("4. 종료")

        choice = input("원하는 작업을 선택하세요 (1~4): ")

        if choice == '1':
            name = input("일정은: ")
            ed = input("날짜(YYYY-MM-DD HH:MM): ")
            edate = datetime.strptime(ed, '%Y-%m-%d %H:%M')
            add_event(name, edate)
        elif choice == '2':
            show_events()
        elif choice == '3':
            remain_events()
        elif choice == '4':
            break
        print("-"*100)
        input("계속하려면 아무키나 누르세요...")

if __name__ == "__main__":
    main()