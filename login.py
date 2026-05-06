import cgi
import sqlite3

form = cgi.FieldStorage()

username = form.getvalue("username")
password = form.getvalue("password")

message = ""

if username and password:

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()

    if user:
        message = f"Welcome {username}"
    else:
        message = "Invalid Username or Password"

    conn.close()

print("Content-Type: text/html")
print()

print(f"""
<html>

<head>

<title>Login</title>

<style>
body {{
    background:#121212;
    color:white;
    font-family:Arial;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}}

.container {{
    background:#1e1e1e;
    padding:30px;
    border-radius:10px;
    width:300px;
}}

input, button {{
    width:100%;
    padding:10px;
    margin-top:10px;
    border:none;
    border-radius:5px;
}}

button {{
    background:#2196F3;
    color:white;
}}

.message {{
    margin-top:15px;
    color:#00ff99;
}}
</style>

</head>

<body>

<div class="container">

<h2>User Login</h2>

<form method="POST">

<input type="text" name="username" placeholder="Username" required>

<input type="password" name="password" placeholder="Password" required>

<button type="submit">Login</button>

</form>

<div class="message">{message}</div>

</div>

</body>

</html>
""")