from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

DATA_FILE = "apps.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

@app.route("/")
def home():
    return "Backend is running on Render"

@app.route("/create", methods=["POST"])
def create():
    data = load_data()
    url = request.json.get("url")

    item = {
        "id": len(data) + 1,
        "url": url,
        "status": "active"
    }

    data.append(item)
    save_data(data)

    return jsonify(item)

@app.route("/apps", methods=["GET"])
def apps():
    return jsonify(load_data())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
