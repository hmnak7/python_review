from datetime import datetime
import os

events = []
now = datetime.now().strftime('%Y-%m-%d %H:%M')

def add_event(name, edate):
    edate2 = edate.strftime('%Y-%m-%d %H:%M')
    events.append([name, edate2])
    save_event()

def clear_screen():
    os.system('cls')if os.name == 'nt' else os.system('clear')

def load_event():
    with open("python/0805/events.txt", "w") as f:
        for line in f:
            event_name, event_date = line.strip().split("|")
            events.append([event_name, event_date])

def save_event():
    with open("python/0805/events.txt", "w") as f:
        for event_name, event_date in events:
            f.write(f"{event_name}|{event_date}\n")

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
        print("2. 모든 일정 보기")
        print("3. 남은 일정 보기")
        print("4. 종료")

        choice = input("원하는 직업을 선택하세요 (1~4)")

        if choice == '1':
            name = input("일정은: ")
            ed = input("날짜(YYYY-MM-DD HH:MM):")
            edate = datetime.strptime(ed,'%Y-%m-%d %H:%M')
            add_event(name, edate)
        elif choice == '2':
            show_events()
        elif choice == '3':
            remain_events()
        elif choice == '4':
            break
        print("-"*100)
        input("계속하려면 아무키나 누르세요.")

if __name__ == "__main__":
    main()