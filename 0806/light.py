import os
def clear_screen():
    os.system('cls' if os.name=='nt' else 'clear')

def lights_status(lights):
    
    print("=" * 53)
    print("[", end=" ")
    for i, status in enumerate(lights, start=1):
        state = "💡" if status == 1 else "📵"        
        print(f"{i}:{state} ,", end=" ")
    print("]")
    print("=" * 53)

def control_light(lights, room, status):
    lights[room-1] = status
    return lights

def user_input_control():
    lights = [1, 0, 1, 0, 1, 0, 0]
    while True:
        clear_screen()
        lights_status(lights)
        try:
            room = int(input("▶ 방을 선택하세요 (1-7), 0:종료 => "))
            if room ==0: break
            if room < 0 or room > len(lights):
                print("잘못된 방 번호입니다. 다시 입력해 주세요")
                continue
            status = int(input("▶ 조명 상태 (1: 켜짐, 0: 꺼짐) => "))
            if status not in [0, 1]:
                print("잘못된 값 입니다. 1 또는 0을 입력하세요")
                continue
            lights = control_light(lights, room, status)
        except ValueError:
            print("숫자를 입력해 주세요")
        except Exception as e:
            print(f"예외 발생: {e.__class__.__name__} - {e}")

user_input_control()