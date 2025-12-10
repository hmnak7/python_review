### 가계부 프로그램 (for SGLite)
import mysql.connector
# import pymysql
import sqlite3
import os

class ExpenseTracker:

    # def __init__(self):
    #     self.expenses = []

    # DB연결(접속), 테이블 생성
    def __init__(self, name, host="localhost", user="root", password="1234", database="expenses_db"):
        self.name = name        # 사용자 이름

        # self.dbname = dbname    # 데이터베이스 이름
        # self.conn = sqlite3.connect(self.dbname)

        self.conn = mysql.connector.connect(
            host = host,
            user = user,
            password = password,
            port = 3306,
            charset ='utf8mb4',
            collation ='utf8mb4_general_ci'
        )
        self.cursor = self.conn.cursor()

        # 데이터베이스 생성 (데이터베이스 생성 권한이 있어야 함)
        self.cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database} DEFAULT CHARACTER SET utf8mb4")
        self.conn.database = database

        self.create_table()
    
    def create_table(self):
        # cursor = self.conn.cursor()
        self.cursor.execute("""
           CREATE TABLE IF NOT EXISTS expenses (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(50) NOT NULL,
                date VARCHAR(20) NOT NULL,
                item VARCHAR(100) NOT NULL,
                amount INT NOT NULL
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)
        self.conn.commit()

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def show_menu(self):
        print(f"===== {self.name} 가계부 =====")
        print("1: 지출 입력")
        print("2: 지출 목록 보기")
        print("3: 총 지출 확인")
        print("4: 종료")

    def add_expense(self):
        date = input("날짜를 입력하세요 (예: 11-19): ")
        item = input("지출 항목을 입력하세요: ")
        amount = int(input("금액을 입력하세요: "))

        # self.ecpenses 리스트에 값 추가
        # self.expenses.append({'date':date, 'item':item, 'amount':amount})

        # SQLite에 값 추가
        # cursor = self.conn.cursor()
        self.cursor.execute("""
                       INSERT INTO expenses (name, date, item, amount)
                       VALUES (%s, %s, %s, %s)
                       """,
                       (self.name, date, item, amount))
        self.conn.commit()

        print("지출이 기록되었습니다.")

    def show_expense(self):

        # cursor = self.conn.cursor()
        self.cursor.execute("SELECT date, item, amount FROM expenses WHERE name=%s", (self.name,))
        rows = self.cursor.fetchall()  # 리스트내 튜플 형태로 반환

        print(f"==== {self.name} 지출목록 ====")
        print("날짜\t\t항목\t\t금액")
        print("-" * 50)

        # for expense in self.expenses:   # 리스트에서 출력
        for expense in rows:              # SQLite에서 출력
            # print(f"{expense['date']}\t\t{expense['item']}\t\t{expense['amount']:,}원")
            print(f"{expense[0]}\t\t{expense[1]}\t\t{expense[2]:,}원")

    
    def get_total(self):

        # cursor = self.conn.cursor()
        self.cursor.execute("SELECT SUM(amount) FROM expenses WHERE name=%s", (self.name,))
        total = self.cursor.fetchone()[0] or 0 # 튜플 형태로 반환
        # total = sum([expense['amount'] for expense in self.expenses])
        print(f"총 지출: {total:,}원")
    
    def close(self):
        self.cursor.close()
        self.conn.colse()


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
                self.close()
                break

            print("-"*100)
            input("아무키나 누르세요...")

# tracker = ExpenseTracker()
# tracker = ExpenseTracker("홍길동")
tracker = ExpenseTracker("이순신")

tracker.main()