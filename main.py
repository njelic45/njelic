from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import matplotlib.pyplot as plt
import pandas as pd

app = Flask(__name__)

db = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="root@Admin1",
    database="njelic"
)
conn.commit()
cursor = conn.cursor(dictionary = True)

cursor.execute("CREATE DATABASE IF NOT EXISTS njalic")
cursor.execute("USE njelic")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS""")
cursor = conn.cursor()

@app.route('/index')
def home():
    return render_template("index.html")

@app.route('/signup', methods=['GET','POST'])
def signup():
    if request.methods == 'POST':
        fullname = request.form['fullname']
        email = request.form['email']
        password = request.form['password']

        try:
            cursor.execute("""INSERT INTO users (fullname, email, password) VALUES (%s, %s, %s)""",(fullname, email, password))
            conn.commit()
            return render_template("")
        except:
            return render_template("login.html")

@app.route('/login', methods=['GET','POST'])
def login():
    if request.methods == 'POST':
        email = request.form['email']
        password = request.form['password']

        cursoe.execute("""
            SELECT * FROM njelic WHERE email=%s AND password=%s"""",(email, password))
        user = cursor.fetchone()

        if user:
            if user['password'] == password:
                session
            return redirect('/home')
        else:
            return "Invalid email or password"

url = 'Apple_data.csv'

data = pd.read_csv(url)
data.dropna(inplace=True)
plt.plot(data["year"], data["kwh"])
plt.title("Electricity Usage Over Time")
plt.saefig("static/charts/trend.png")
plt.plot()
trend = final_data.groupby("Year")["kWh"].mean()


if __name__ == '__main__':
    app.run(debug=True)