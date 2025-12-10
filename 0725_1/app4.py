from flask import Flask, make_response, render_template
from flask_cors import CORS
import json
import sqlite3

app = Flask(__name__)
CORS(app)

def get_db_connection():
    conn = sqlite3.connect('python/0725_1/0725_customer.db')
    return conn

conn = get_db_connection()
cursor = conn.cursor()
cursor.execute("SELECT * FROM customer")
customer_tuples = cursor.fetchall()
columns = [desc[0] for desc in cursor.description]
conn.close()

def get_all_customers():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM customer')
    customers = cursor.fetchall()
    conn.close()
    return customers

@app.route('/', methods=['GET'])
def index():
    customers = get_all_customers()
    columns = ["고객ID", "이름", "나이", "성별", "구매금액", "구매날짜"]
    return render_template('test.html', customers=customers, columns=columns)

@app.route('/api', methods=['GET'])
@app.route('/api/<int:data_id>', methods=['GET'])
def get_data(data_id=1):

    if data_id == 1:
        dim = list(zip(*customer_tuples))
        result = {k: list(v) for k, v in zip(columns, dim)}
    elif data_id == 2:
        result = [dict(zip(columns, customer)) for customer in customer_tuples]
    elif data_id == 3:
        result = {customer[0]:dict(zip(columns[1:], customer[1:])) for customer in customer_tuples}
    else:
        result = {'error': '잘못된 데이터 ID입니다.'}, 404

    response = make_response(json.dumps(result, ensure_ascii=False))
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    return response

if __name__ == '__main__':
    app.run(debug=True)