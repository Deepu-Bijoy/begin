from flask import Flask,render_template
import mysql.connector

app=Flask(__name__)


DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "root",
    "database": "training"
}
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/user/add')
def add_user():
    conn= get_db_connection()
    cursor =conn.cursor()

    # sql ="INSERT INTO users(name,email)VALUES(%s,%s)"
    # values=("Deepu","db@gmail.com")

    cursor.execute("DELETE FROM users WHERE name='Deepu'")
    conn.commit()

    cursor.close()
    conn.close()

    return "Deleted Succsessfully"
    

@app.route('/')
def Home():
    return "Hello World"
 
@app.route('/second')
def second():
    return "Second page"

@app.route('/user/<username>')
def users(username):
    return f"<h1>Hello {username} welcome to program"


@app.route('/html')
def html():
    return render_template('index.html')

app.run(debug=True)
