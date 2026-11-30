from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)

CORS(app, origins=[
    "https://yourwebsite.infinityfreeapp.com"
])

@app.route("/")
def home():
    return jsonify({
        "message": "Python API is running!"
    })

@app.route("/api/hello")
def hello():
    return jsonify({
        "status": "success",
        "message": "Hello from Python backend"
    })
