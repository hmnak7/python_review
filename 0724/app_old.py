from flask import Flask, make_response
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

@app.route('/api', methods=['GET'])
def get_data():
    result = [{'제품코드': 'P001',
                '제품명': '노트북',
                '카테고리': '전자기기',
                '재고수량': 50,
                '가격': 1200000,
                '입고일': '2024-02-01'},
                {'제품코드': 'P002',
                '제품명': '스마트폰',
                '카테고리': '전자기기',
                '재고수량': 100,
                '가격': 850000,
                '입고일': '2024-02-15'},
                {'제품코드': 'P003',
                '제품명': '이어폰',
                '카테고리': '액세서리',
                '재고수량': 200,
                '가격': 180000,
                '입고일': '2024-03-01'}
            ]
    response = make_response(json.dumps(result, ensure_ascii=False))
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    return response

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
