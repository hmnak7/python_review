from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# MySQL 연결 설정
def get_db_connection():
    conn = mysql.connector.connect(
        host="192.168.0.134",      # DB 서버 주소
        user="root",           # DB 사용자
        password="1234",    # DB 비밀번호
        database="employee_db",     # DB 이름
        charset="utf8mb4"
    )
    return conn


# 직원 목록 조회
@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT id, NAME AS name, email, department, salary, hire_date
        FROM employees
    """)
    employees = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html', employees=employees)


# 직원 상세 보기
@app.route('/view/<int:id>')
def view_employee(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT id, NAME AS name, email, department, salary, hire_date
        FROM employees
        WHERE id = %s
    """, (id,))
    employee = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('view.html', employee=employee)


# 직원 추가
@app.route('/add', methods=['GET', 'POST'])
def add_employee():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        department = request.form['department']
        salary = request.form['salary']
        hire_date = request.form['hire_date']

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO employees (NAME, email, department, salary, hire_date)
            VALUES (%s, %s, %s, %s, %s)
        """, (name, email, department, salary, hire_date))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('index'))

    return render_template('add.html')


# 직원 수정
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_employee(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        department = request.form['department']
        salary = request.form['salary']
        hire_date = request.form['hire_date']

        cursor.execute("""
            UPDATE employees
            SET NAME=%s, email=%s, department=%s, salary=%s, hire_date=%s
            WHERE id=%s
        """, (name, email, department, salary, hire_date, id))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('index'))

    cursor.execute("""
        SELECT id, NAME AS name, email, department, salary, hire_date
        FROM employees
        WHERE id = %s
    """, (id,))
    employee = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('edit.html', employee=employee)


# 직원 삭제
@app.route('/delete/<int:id>', methods=['GET'])
def delete_employee(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
