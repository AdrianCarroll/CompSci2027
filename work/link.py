from flask import Flask, render_template, url_for, request
app = Flask(__name__)
import sqlite3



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
@app.route('/form', methods=["POST"])
def form():
    data=request.form
    print(data)
    db_connection = sqlite3.connect("workdatabase.db")
    cursor = db_connection.cursor()
    addData = '''insert into users (name,email,age) values (?,?,?)'''
    cursor.execute(addData,(data['fname'],data['email'],data['age']))
    db_connection.commit()
    return "Thanks"

if __name__ == '__main__':
    app.run()