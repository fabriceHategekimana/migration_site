import os
import sys
from flask import Flask, render_template_string

REQUIRED_FILES = [
    'about.txt', 'backup.txt', 'changelog.txt', 'chat.png', 'chien.png',
    'config.txt', 'contact.txt', 'data.txt', 'debug.txt', 'doc.txt',
    'error.txt', 'index.txt', 'info.txt', 'input.txt', 'output.txt',
    'readme.md', 'script.txt', 'temp.txt', 'test.txt', 'todo.txt',
    'trace.log', 'version.txt'
]

def check_src_files():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    src_dir = os.path.join(base_dir, 'src')
    
    if not os.path.isdir(src_dir):
        print(f"Error: Directory 'src' is missing in {base_dir}")
        sys.exit(1)
        
    missing_files = []
    for f in REQUIRED_FILES:
        if not os.path.isfile(os.path.join(src_dir, f)):
            missing_files.append(f)
            
    if missing_files:
        print(f"Error: The following files are missing in 'src': {', '.join(missing_files)}")
        sys.exit(1)

check_src_files()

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
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(debug=True)
