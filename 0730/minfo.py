import csv
import os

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
