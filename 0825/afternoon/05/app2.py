from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route('/')
def home(filename='index'):
    return render_template(filename+'.html', template_name=filename, current_time= datetime.now())

@app.route('/images/<path:filename>')
def images(filename):
    return send_from_directory("static/ images", filename)

@app.route('/css/<path:filename>')
def css(filename):
    return send_from_directory("static/css", filename)

@app.route('/js/<path:filename>')
def js(filename):
    return send_from_directory("static/js", filename)

@app.route('/fonts/<path:filename>')
def fonts(filename):
    return send_from_directory("static/ fonts". filename)