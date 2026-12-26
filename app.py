import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    data_dir = os.environ.get("DATA_DIR", "data")

    os.makedirs(data_dir, exist_ok=True)

    return "Hello from Updated Jenkins Flask Application!"
