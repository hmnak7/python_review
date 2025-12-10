from flask import Flask, render_template_string

app = Flask(__name__)

sample_params = {
    'search': '노트북',
    'min_price': '1000000',
    'max_price': '2000000',
    'sort': 'price_desc'
}

html_doc = '''
    <h2>상품 리스트</h2>
    <table border="1" style="background:#eee;">
        <tr><th>파라미터3</th><th>값3</th></tr>
        {% for key, value in params3.items() %}
        <tr><td>{{ key }}</td><td>{{ value }}</td></tr>
        {% endfor %}
    </table>
'''

@app.route('/')
@app.route('/products')
def product_list():

    return render_template_string(html_doc, params3=sample_params)
    # return render_template("products.html", params3=sample_params)

if __name__ == '__main__':
    app.run(debug=True)