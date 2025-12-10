import csv
import os
import json

def write_csv(filename, data, header=[]):
    with open(filename, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        if header: 
            writer.writerow(header)
        writer.writerows(data)
    
def read_csv(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return [row for row in csv.reader(f)]
    
def save_file(filename, text):
    with open(filename, mode='w', encoding='utf-8') as file:
        file.write(text)


def read_file(filename):
    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        return None
    
def write_file4csv(filename):
    name = input("이름: ")
    email = input("이메일: ")

    if not os.path.exists(filename) or os.path.getsize(filename) == 0:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("이름, 이메일\n")

    with open(filename, "a+", encoding="utf-8") as f:
        if ',' in name: name = f'"{name}"'
        if ',' in email: email = f'"{email}"'
        f.write(f'''{name}, {email}\n''')

def read_file4csv(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
    return content

def create_json(filename):
    name = input("이름: ")
    age = int(input("나이: "))
    major = input("전공: ")
    student = {
        "name": name,
        "age": age,
        "major": major
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(student, f, ensure_ascii=False, indent=4)

def read_json(filename):
    with open(filename, "r", encoding="utf-8") as f:
        student = json.load(f)
    # print(type(student))
    # print(student['name'])
    return student

def json_to_csv(jsonfile, csvfile):
    try:
        with open(jsonfile, "r", encoding="utf-8") as json_file:
            # 문자열을 객체로 변환
            students = json.load(json_file)
            
            with open(csvfile, "w", encoding="utf-8", newline='') as f:
                writer = csv.writer(f)

                # 헤더(컬럼) 작성
                writer.writerow(students[0].keys()) 

                # 값 작성
                for row in students: 
                    writer.writerow(row.values())
                    
            print("CSV 파일이 성공적으로 생성되었습니다.")
    except FileNotFoundError:
        print("학생 정보 파일이 없습니다.")

def read_students(filename):
    data = {}
    with open(filename, 'r', encoding='utf-8') as f:
        header = next(f).strip().split(',')  
        for line in f:
            values = line.strip().split(',')
            for k, v in zip(header, values):
                if k not in data:
                    data[k] = []
                data[k].append(int(v) if v.isdigit() else v)
        return data
    
def read_students(filename, opt=1):
    
    if opt==1:
        data = {}
        with open(filename, 'r', encoding='utf-8') as f:
            #header = f.readline().strip().split(",")
            header = next(f).strip().split(',')  
            for line in f:
                values = line.strip().split(',')
                for k, v in zip(header, values):
                    if k not in data:
                        data[k] = []
                    data[k].append(int(v) if v.isdigit() else v)
    elif opt==2:
        data = []
        with open(filename, 'r', encoding='utf-8') as f:
            header = next(f).strip().split(',')
            for line in f:
                values = line.strip().split(',')
                s = {k: (int(v) if v.isdigit() else v) for k, v in zip(header, values)}
                data.append(s)
    return data