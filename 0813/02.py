# 가계부 프로그램
import os

class ExpenseTracker:

    def __init__(self):
        self.expenses = []

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show_menu(self):
        print("===== 가계부 =====")
        print("1: 지출 입력")
        print("2: 지출 목록 보기")
        print("3: 총 지출 확인")
        print("4: 종료")

    def add_expense(self):
        date = input("날짜를 입력하세요 (예: 11-19): ")
        item = input("지출 항목을 입력하세요: ")
        amount = int(input("금액을 입력하세요: "))

        self.expenses.append({'date':date, 'item':item, 'amount':amount})

        print("지출이 기록되었습니다.")

    def show_expense(self):
        print("날짜\t\t항목\t\t금액")
        print("-" * 50)
        for expense in self.expenses:
            print(f"{expense['date']}\t\t{expense['item']}\t\t{expense['amount']:,}원")
    
    def get_total(self):

        ## 리스트 컴프리헨션
        total = sum([expense['amount'] for expense in self.expenses])
        print(f"총 지출: {total:,}원")

    def main(self):
        
        while True:
            
            self.clear_screen()            
            self.show_menu()            
            choice = input("원하는 작업을 선택하세요: ")
            print("-" * 100)

            if choice == '1':
                self.add_expense()                
            elif choice == '2':
                self.show_expense()
            elif choice == '3':
                self.get_total()
            elif choice == '4':
                print("프로그램을 종료합니다.")
                break

            print("-"*100)
            input("아무키나 누르세요...")

tracker = ExpenseTracker()
tracker.main()