import os
import datetime

def file_info(file_path):

    # 바이트단위 사이즈
    file_size = os.path.getsize(file_path)
    # 파일시간 확인 (초단위, 유닉스 시간)
    # times = os.path.getctime(file_path)
    times = os.path.getmtime(file_path)
    # times = os.path.getatime(file_path)

    date_obj = datetime.datetime.fromtimestamp(times)
    date_str = date_obj.strftime('%Y-%m-%d %H:%M:%S')

    print(f"크기: {file_size} bytes")
    print(f"날짜: {date_obj}")

file_info("python/0808/001.ipynb")