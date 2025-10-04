import sqlite3
from flask import Flask, request, render_template_string
import pickle
import base64

app = Flask(__name__)

# VULNERABILITY 1: Hardcoded Secret Key (CWE-798)
app.secret_key = 'super_secret_key_12345'
API_KEY = 'sk-1234567890abcdef'

# VULNERABILITY 2: SQL Injection (CWE-89)
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Vulnerable: Direct string concatenation in SQL query
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        cursor.execute(query)
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return 'Login successful!'
        return 'Login failed!'
    
    return '''
        <form method="post">
            Username: <input type="text" name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Login">
        </form>
    '''

# VULNERABILITY 3: Cross-Site Scripting (XSS) (CWE-79)
@app.route('/search')
def search():
    query = request.args.get('q', '')
    # Vulnerable: Directly rendering user input without escaping
    html = f'<h1>Search Results for: {query}</h1>'
    return render_template_string(html)

# VULNERABILITY 4: Insecure Deserialization (CWE-502)
@app.route('/load_data', methods=['POST'])
def load_data():
    data = request.form.get('data')
    # Vulnerable: Unpickling untrusted data
    decoded = base64.b64decode(data)
    obj = pickle.loads(decoded)
    return f'Data loaded: {obj}'

# VULNERABILITY 5: Missing Authentication (CWE-306)
@app.route('/admin/delete_user/<int:user_id>')
def delete_user(user_id):
    # Vulnerable: No authentication check on admin endpoint
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute(f'DELETE FROM users WHERE id={user_id}')
    conn.commit()
    conn.close()
    return f'User {user_id} deleted'

@app.route('/')
def home():
    return '''
        <h1>Vulnerable Flask App</h1>
        <p>This app contains intentional security vulnerabilities for testing.</p>
        <ul>
            <li><a href="/login">Login (SQL Injection)</a></li>
            <li><a href="/search?q=test">Search (XSS)</a></li>
            <li><a href="/admin/delete_user/1">Admin Panel (No Auth)</a></li>
        </ul>
    '''

if __name__ == '__main__':
    # VULNERABILITY 6: Debug mode in production (CWE-489)
    app.run(debug=True, host='0.0.0.0')
