from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from blockchain import Blockchain

app = Flask(__name__)
app.secret_key = 'your_secret_key'
blockchain = Blockchain()

# Initialize SQLite Database
def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('''CREATE TABLE IF NOT EXISTS users 
                    (id INTEGER PRIMARY KEY, username TEXT, password TEXT)''')
    conn.execute('''CREATE TABLE IF NOT EXISTS bookings 
                    (id INTEGER PRIMARY KEY, user_id INTEGER, sport TEXT, location TEXT, time TEXT, hash TEXT)''')
    conn.close()

# Root Route
@app.route('/')
def index():
    return redirect(url_for('signin'))

# Sign-in page
@app.route('/signin', methods=['GET', 'POST'])
def signin():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username=? AND password=?', (username, password))
        user = cursor.fetchone()
        conn.close()
        if user:
            session['user_id'] = user[0]
            return redirect(url_for('dashboard'))
        else:
            return "Invalid credentials"
    return render_template('signin.html')

# Sign-up page
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = sqlite3.connect('database.db')
        conn.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, password))
        conn.commit()
        conn.close()
        return redirect(url_for('signin'))
    return render_template('signup.html')

# Dashboard after login
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('signin'))
    return render_template('dashboard.html')

# Court Booking
@app.route('/book', methods=['GET', 'POST'])
def book():
    if request.method == 'POST':
        sport = request.form['sport']
        location = request.form['location']
        time = request.form['time']
        user_id = session['user_id']
        
        # Create a hash of booking details
        booking_details = f"{user_id}-{sport}-{location}-{time}"
        booking_hash = blockchain.hash(booking_details)
        
        conn = sqlite3.connect('database.db')
        conn.execute('INSERT INTO bookings (user_id, sport, location, time, hash) VALUES (?, ?, ?, ?, ?)',
                     (user_id, sport, location, time, booking_hash))
        conn.commit()
        conn.close()

        return redirect(url_for('blockchain_demo', booking_hash=booking_hash))
    return render_template('booking.html')

# Coaching Info
@app.route('/coaching')
def coaching():
    return render_template('coaching.html')

# Blockchain Demo
@app.route('/blockchain_demo/<booking_hash>')
def blockchain_demo(booking_hash):
    return render_template('blockchain_demo.html', booking_hash=booking_hash)

# Communicate with Others
@app.route('/chat')
def chat():
    return render_template('chat.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
