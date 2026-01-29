import mysql.connector
from flask import Flask, render_template, request
import re

app = Flask(__name__)

@app.route('/login', methods=['GET', 'POST'])
def login():
    msg = ''
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:
        username = request.form['username']
        password = request.form['password']
        
        # Connect to the database
        mydb = mysql.connector.connect(
            host='remotemysql.com',
            user='Rz8hqnldk4',
            password='nd0wK03xe',
            database='Rz8hqnldk4'
        )
        mycursor = mydb.cursor()
        
        # Query to check if the user exists
        mycursor.execute('SELECT * FROM LoginDetails WHERE Name = %s AND Password = %s', (username, password))
        account = mycursor.fetchone()
        
        if account:
            print("Login successful!")
            name = account[1]
            id = account[0]
            msg = f'Logged in as {name} with ID {id}'
            return render_template('index.html', name=name, id=id, msg=msg)
        else:
            msg = 'Incorrect Credentials. Kindly check username and/or password.'
            return render_template('login.html', msg=msg)
    else:
        return render_template('login.html')
    
@app.route('/logout')
def logout():
    name = ''
    id = ''
    msg = 'Logged out successfully.'
    return render_template('login.html', msg=msg, name=name, id=id)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    msg = ''
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form and 'email' in request.form:
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        mydb = mysql.connector.connect(
            host = 'remoteysql.com',
            user = 'Rz8hqnlk4',
            password = 'nd6wK03xe0',
            database = 'Rz8hqnlk4'
        )
        mycursor = mydb.cursor()
        print(username)
        mycursor.execute('SELECT * FROM LoginDetails WHERE Name = %s AND Email_id = %s', (username, password))
        account = mycursor.fetchone()
        print(account)

        if account:
            msg = 'Account already exists!'
        elif not re.match(r'^[^\d]*@[^\d]*\.\.[^\d]*$', email):
            msg = 'Invlid email address!'
        elif not re.match(r'(A-Za-z0-9)+', username):
            msg = 'Username must conatian only characters and numbers!'
        elif not username or not password or not email:
            msg = 'Kindly fill the details'
        else:
            mycursor.execute('INSERT INTO LoginDetails VALUES (NULL, %s, %s, %s)', (username, password, email))
            mydb.commit()
            msg = 'Your Registeration is Successful'
            name = username
            return render_template('index.html', msg=msg, name=name)
    elif request.method == 'POST':
        msg = 'Kindly fill the details!'
    return render_template('register.html', msg=msg)

if __name__ == '__main__':
    app.run(debug=True)
