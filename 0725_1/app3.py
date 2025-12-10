from flask import Flask, make_response
from flask_cors import CORS
import json
import sqlite3

app = Flask(__name__)
CORS(app)

conn = sqlite3.connect('python/0725_1/0725_customer.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM customer")
customer_tuples = cursor.fetchall()

columns = [desc[0] for desc in cursor.description] # 컬럼명 리스트 추출
conn.close()

@app.route('/api/<int:rn>', methods=['GET'])
def get_data(rn=1):

    if rn == 1:
        customs = list(zip(*customer_tuples))  
        result = {k:list(v) for k, v in zip(columns,customs)}
    elif rn == 2:
        result = [dict(zip(columns, customer)) for customer in customer_tuples]
    elif rn == 3:
        result = {customer[0]:dict(zip(columns[1:], customer[1:])) for customer in customer_tuples}
    else:
        result = {'error': '잘못된 데이터 ID입니다.'},404

    response = make_response(json.dumps(result, ensure_ascii=False))
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    return response

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)