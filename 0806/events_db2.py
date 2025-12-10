from datetime import datetime
import os
import models
import importlib
importlib.reload(models)

from wcwidth import wcswidth

def hangul_center(text, width, fill=' '):
    text_width = wcswidth(text)
    if text_width >= width:
        return text
    pad = width - text_width
    left = pad // 2
    right = pad - left
    return (fill * left) + text + (fill * right)

def print_menu():

    menu_width = 44

    print("=" * menu_width)
    print(hangul_center("일정 관리 프로그램", menu_width))
    print("=" * menu_width)
    print(f"{'1. 일정 추가':<22}{'2. 모든 일정':<22}")
    print(f"{'3. 남은 일정':<22}{'4. 일정 수정':<22}")
    print(f"{'5. 일정 삭제':<22}{'q. 종료':<22}")
    print("=" * menu_width)


def print_menu2():
    # ANSI escape 코드
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

    menu_width = 44

    print(OKCYAN + BOLD)
    print("=" * menu_width)
    print(hangul_center("일정 관리 프로그램", menu_width))
    print("=" * menu_width)
    print(OKGREEN + f"{'1. 일정 추가':<22}{'2. 모든 일정':<22}")
    print(f"{'3. 남은 일정':<22}{'4. 일정 수정':<22}")
    print(OKBLUE + f"{'5. 일정 삭제':<22}{WARNING + 'q. 종료':<22}")
    print(ENDC + "=" * menu_width)
    print(ENDC, end='')

def clear_screen():
    os.system('cls' if os.name=='nt' else 'clear')

def show_events():
    datas = models.load_events()

    if not datas:
        print("일정이 없습니다.")
        return

    print("\n[모든 일정]")
    for event_id, event_name, event_date in datas:
        event_date = event_date.strftime('%Y-%m-%d %H:%M')
        print(f"- {event_id}: {event_name} : {event_date}")

def remain_events():
    datas = models.load_remain_events()

    if not datas:
        print("일정이 없습니다.")
        return

    print("\n[남은 일정]")
    for event_id, event_name, event_date in datas:
        event_date = event_date.strftime('%Y-%m-%d %H:%M')
        print(f"- {event_id}: {event_name} : {event_date}")

def add_event():
    event_name = input("일정 이름: ")
    event_date_str = input("날짜(YYYY-MM-DD HH:MM): ")
    event_date = datetime.strptime(event_date_str, '%Y-%m-%d %H:%M')
    models.save_event(event_name, event_date)
    print("일정이 추가되었습니다.")

def modify_events():
    datas = models.load_events()

    if not datas:
        print("일정이 없습니다.")
        return

    print("\n[수정할 일정]")
    for event_id, event_name, event_date in datas:
        event_date = event_date.strftime('%Y-%m-%d %H:%M')
        print(f"- {event_id}: {event_name} : {event_date}")

    id_to_modify = int(input("수정할 일정의 ID를 입력하세요: "))
    new_name = input("새로운 일정 이름: ")
    new_date_str = input("새로운 날짜(YYYY-MM-DD HH:MM): ")
    new_date = datetime.strptime(new_date_str, '%Y-%m-%d %H:%M')
    models.modify_event(new_name, new_date, id_to_modify)
    print("일정이 수정되었습니다.")

def delete_events():
    datas = models.load_events()

    if not datas:
        print("일정이 없습니다.")
        return

    print("\n[삭제할 일정]")
    for event_id, event_name, event_date in datas:
        event_date = event_date.strftime('%Y-%m-%d %H:%M')
        print(f"- {event_id}: {event_name} : {event_date}")

    id_to_delete = int(input("삭제할 일정의 ID를 입력하세요: "))
    models.delete_event(id_to_delete)
    print("일정이 삭제되었습니다.")

def main():
    models.create_table()
    while True:
        clear_screen()
        print_menu()
        choice = input("원하는 작업을 선택하세요 (1~5, q: 종료): ")

        if choice == '1':                        
            add_event()
        elif choice == '2':
            show_events()
        elif choice == '3':
            remain_events()
        elif choice == '4':
            modify_events()
        elif choice == '5':
            delete_events()
        elif choice == 'q':
            break
        print("-"*100)
        input("계속하려면 아무키나 누르세요...")

if __name__ == "__main__":
    main()
