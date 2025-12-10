import openpyxl
import mysql.connector

workbook = openpyxl.load_workbook(r'C:\temp\2025\0827\file.xlsx')
sheet = workbook.active

conn = mysql.connector.connect(
    host='192.168.0.129',
    user='root',
    password='1234',
    database='mydb',
    charset='utf8mb4',
    collation='utf8mb4_general_ci'
)

cursor = conn.cursor()

insert_query = '''
INSERT INTO score (name, dept, p_score, m_score, f_score, h_score)
VALUES (%s, %s, %s, %s, %s, %s)
'''

for row in sheet.iter_rows(min_row=3, min_col=2, values_only=True):
    #print(row)
    cursor.execute(insert_query, row)

conn.commit()

cursor.close()
conn.close()