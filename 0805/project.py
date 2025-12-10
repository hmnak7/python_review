def show_menu():
    print("\n===== 투두 리스트 앱 =====")
    print("1. 할 일 추가")
    print("2. 할 일 삭제")
    print("3. 할 일 목록 보기")
    print("4. 완료 상태 변경")
    print("5. 종료")

def add_task(tasks):
    task = input("추가할 할 일을 입력하세요: ")
    tasks.append({"name": task, "done": False})
    print(f"✅ '{task}' 할 일이 추가되었습니다.")

def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        index = int(input("삭제할 할 일 번호를 입력하세요: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"🗑️ '{removed['name']}' 할 일이 삭제되었습니다.")
        else:
            print("⚠️ 유효하지 않은 번호입니다.")
    except ValueError:
        print("⚠️ 숫자를 입력해주세요.")

def show_tasks(tasks):
    print("\n📋 현재 할 일 목록:")
    if not tasks:
        print("  (할 일이 없습니다.)")
    else:
        for i, task in enumerate(tasks, 1):
            status = "✔️" if task["done"] else "❌"
            print(f"  {i}. [{status}] {task['name']}")

def toggle_done(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        index = int(input("상태를 변경할 할 일 번호를 입력하세요: ")) - 1
        if 0 <= index < len(tasks):
            tasks[index]["done"] = not tasks[index]["done"]
            status = "완료" if tasks[index]["done"] else "미완료"
            print(f"🔄 '{tasks[index]['name']}' 상태가 '{status}'로 변경되었습니다.")
        else:
            print("⚠️ 유효하지 않은 번호입니다.")
    except ValueError:
        print("⚠️ 숫자를 입력해주세요.")

def main():
    tasks = []
    while True:
        show_menu()
        choice = input("원하는 메뉴 번호를 선택하세요: ")
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            delete_task(tasks)
        elif choice == '3':
            show_tasks(tasks)
        elif choice == '4':
            toggle_done(tasks)
        elif choice == '5':
            print("👋 투두 리스트 앱을 종료합니다.")
            break
        else:
            print("⚠️ 잘못된 입력입니다. 1~5 중에서 선택하세요.")

if __name__ == "__main__":
    main()
