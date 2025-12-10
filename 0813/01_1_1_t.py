### 장바구니 리스트
'''
1: 항목 추가
2: 항목 삭제
3: 목록 보기
4: 종료
원하는 작업을 선택하세요:
'''
## 항목: 오이, 호박, 두부, 감자, 배추 ...

import os

class Cart:

    def __init__(self):
        self.items = []

    def show_items(self):
        print("-" * 70)
        print(self.items)
        print("-" * 70)

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_menu(self):
        print("1: 항목 추가")
        print("2: 항목 삭제")
        print("3: 목록 보기")
        print("4: 종료")
        self.show_items()

    def add_item(self):
        while True:
            self.clear_screen()
            self.show_items()
            item = input("추가 항목 (0:상위로): ")
            if item == '0': break
            self.items.append(item)

    def remove_item(self):
        while True:
            self.clear_screen()
            self.show_items()
            item = input("삭제 항목 (0: 상위로): ")
            if item == '0': break
            if item in self.items:
                self.items.remove(item)

    def show_cart_items(self):
        for i, item in enumerate(self.items,1):
            print(f"{i}) {item}")
        input("아무 키나 누르세요...")

    def main(self):
        
        while True:
            self.clear_screen()
            self.show_menu()
            choice = input("원하는 작업을 선택하세요: ")

            if choice == '1':
                self.add_item()
            elif choice == '2':
                self.remove_item()
            elif choice == '3':
                self.show_cart_items()
            elif choice == '4':
                print("프로그램을 종료합니다.")
                break

my_cart = Cart()
my_cart.main()