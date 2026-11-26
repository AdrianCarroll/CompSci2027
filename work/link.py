from flask import Flask, render_template, url_for, request
app = Flask(__name__)

@app.route('/')
@app.route('/page1')
def home_page():
    return render_template('page1.html')
@app.route('/page2')
def survey_page():
    return render_template('page2.html')
@app.route('/page3')
def results_page():
    return render_template('page3.html')

if __name__ == '__main__':
    app.run()