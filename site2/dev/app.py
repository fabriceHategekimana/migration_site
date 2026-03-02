import redis
import requests
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Test App</title>
    <style>
        body {
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        button {
            padding: 20px 40px;
            font-size: 20px;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <button onclick="alert('Cette application marche!')">test.</button>
</body>
</html>
"""


@app.route("/")
def index():
    requests.get("http://localhost")
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(debug=True)
