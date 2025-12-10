import json
import os

# 저장 파일 경로
FILE_PATH = "python/0731/employees.json"

# 기존 데이터 불러오기 (없으면 빈 리스트)
def load_data():
    if os.path.exists(FILE_PATH):
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# 데이터 저장
def save_data(data):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# 직원 추가
def add_employee():
    data = load_data()
    emp_id = input("직원 ID: ")
    # 중복 체크
    if any(emp["id"] == emp_id for emp in data):
        print("⚠️ 이미 존재하는 ID입니다.")
        return
    name = input("이름: ")
    email = input("이메일: ")
    department = input("부서: ")

    new_emp = {
        "id": emp_id,
        "name": name,
        "email": email,
        "department": department
    }

    data.append(new_emp)
    save_data(data)
    print("✅ 직원 추가 완료!")

# 직원 조회
def list_employees():
    data = load_data()
    if not data:
        print("📭 등록된 직원이 없습니다.")
        return
    print("\n📋 전체 직원 목록:")
    for emp in data:
        print(f"ID: {emp['id']}, 이름: {emp['name']}, 이메일: {emp['email']}, 부서: {emp['department']}")

# 직원 수정
def edit_employee():
    data = load_data()
    emp_id = input("수정할 직원 ID: ")
    for emp in data:
        if emp["id"] == emp_id:
            print("현재 정보:")
            print(emp)
            emp["name"] = input(f"새 이름 (현재: {emp['name']}): ") or emp["name"]
            emp["email"] = input(f"새 이메일 (현재: {emp['email']}): ") or emp["email"]
            emp["department"] = input(f"새 부서 (현재: {emp['department']}): ") or emp["department"]
            save_data(data)
            print("✅ 수정 완료!")
            return
    print("❌ 해당 ID를 가진 직원이 없습니다.")

# 직원 삭제
def delete_employee():
    data = load_data()
    emp_id = input("삭제할 직원 ID: ")
    new_data = [emp for emp in data if emp["id"] != emp_id]
    if len(new_data) == len(data):
        print("❌ 해당 ID를 가진 직원이 없습니다.")
    else:
        save_data(new_data)
        print("🗑️ 삭제 완료!")

# 메뉴
def main():
    while True:
        print("\n🛠️ 직원 관리 시스템")
        print("1. 직원 추가")
        print("2. 직원 조회")
        print("3. 직원 수정")
        print("4. 직원 삭제")
        print("5. 종료")
        choice = input("선택 (1-5): ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            list_employees()
        elif choice == "3":
            edit_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            print("👋 프로그램을 종료합니다.")
            break
        else:
            print("❌ 올바른 선택이 아닙니다.")

if __name__ == "__main__":
    main()
