from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route('/')
@app.route('/index.html')
def index_html():
    return render_template("index.html")

@app.route('/myskills.html')
def myskills_html():
    return render_template("myskills.html")

@app.route('/Portfolio.html')
def portfolio_html():
    return render_template("portfolio.html")

@app.route('/Contact.html')
def contact_html():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
