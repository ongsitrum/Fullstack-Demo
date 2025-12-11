from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return "Xin chao! Day la Backend Python (Flask) ket noi voi PostgreSQL"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

