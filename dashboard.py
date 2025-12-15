
from flask import Flask, render_template, jsonify
from flask_socketio import SocketIO

app = Flask(__name__, template_folder="templates")
socketio = SocketIO(app, cors_allowed_origins="*")

LATEST = {}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/latest")
def latest():
    return jsonify(LATEST)

def update_latest(data):
    global LATEST
    LATEST = data
    socketio.emit("update", data)

def run_dashboard():
    print("Dashboard running at http://0.0.0.0:5000")
    socketio.run(app, host="0.0.0.0", port=5000)
