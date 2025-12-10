from flask import Flask, request, Response

app = Flask(__name__)

@app.route('/get', methods=['GET'])
def handle_get_data():

    name = request.args.get('name')
    age = request.args.get('age')
    city = request.args.get('city')
    
    txt = f"[받은 데이터] 이름:{name}, 나이:{age}, 도시:{city}"

    return txt

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')