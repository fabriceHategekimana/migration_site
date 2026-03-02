import csv
from flask import Flask, render_template_string

app = Flask(__name__)


def get_message_from_csv():
    with open("data.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if "Cette application marche!" in row.get("data", ""):
                return row["data"]
    return "Message non trouvé"


MESSAGE = get_message_from_csv()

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
    <button onclick="alert('{{ message }}')">test</button>
</body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML, message=MESSAGE)


if __name__ == "__main__":
    app.run(debug=True)
