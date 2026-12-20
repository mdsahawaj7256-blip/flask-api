
import json
import os
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DATA_FILE = "results.json"


def load():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []


def save(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)


@app.route("/")
def home():
    return jsonify({"status": "ok"})


@app.route("/results", methods=["GET"])
def get_results():
    return jsonify(load())


@app.route("/result", methods=["POST"])
def add_result():
    body = request.get_json(silent=True) or {}
    data = load()
    data.append(body)
    save(data)
    return jsonify({"ok": True, "count": len(data), "added": body}), 201


@app.route("/result/last", methods=["DELETE"])
def delete_last():
    data = load()
    if data:
        data.pop()
        save(data)
    return jsonify({"ok": True, "count": len(data)})


@app.route("/results", methods=["DELETE"])
def delete_all():
    save([])
    return jsonify({"ok": True, "count": 0})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
