import cgi

form = cgi.FieldStorage()

num1 = form.getvalue("num1")
num2 = form.getvalue("num2")
operation = form.getvalue("operation")

result = ""

if num1 and num2 and operation:
    n1 = float(num1)
    n2 = float(num2)

    if operation == "add":
        result = n1 + n2
    elif operation == "subtract":
        result = n1 - n2
    elif operation == "multiply":
        result = n1 * n2
    elif operation == "divide":
        if n2 != 0:
            result = n1 / n2
        else:
            result = "Cannot divide by zero"

print("Content-Type: text/html")
print()

print(f"""
<!DOCTYPE html>
<html>
<head>
    <title>Stylish Python Calculator</title>

    <style>
        body {{
            background-color: #121212;
            color: white;
            font-family: Arial, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }}

        .calculator {{
            background: #1e1e1e;
            padding: 30px;
            border-radius: 15px;
            width: 350px;
            box-shadow: 0px 0px 20px rgba(0,0,0,0.5);
        }}

        h1 {{
            text-align: center;
            margin-bottom: 20px;
        }}

        input, select, button {{
            width: 100%;
            padding: 12px;
            margin-top: 10px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
        }}

        input, select {{
            background: #2b2b2b;
            color: white;
        }}

        button {{
            background: #4CAF50;
            color: white;
            cursor: pointer;
            font-weight: bold;
        }}

        button:hover {{
            background: #45a049;
        }}

        .result {{
            margin-top: 20px;
            text-align: center;
            font-size: 24px;
            color: #00ff99;
        }}
    </style>
</head>

<body>

<div class="calculator">
    <h1>Python Calculator</h1>

    <form method="GET">

        <input type="number" step="any" name="num1" placeholder="Enter First Number" required>

        <input type="number" step="any" name="num2" placeholder="Enter Second Number" required>

        <select name="operation" required>
            <option value="">Select Operation</option>
            <option value="add">Addition (+)</option>
            <option value="subtract">Subtraction (-)</option>
            <option value="multiply">Multiplication (×)</option>
            <option value="divide">Division (÷)</option>
        </select>

        <button type="submit">Calculate</button>

    </form>

    <div class="result">
        Result: {result}
    </div>

</div>

</body>
</html>
""")