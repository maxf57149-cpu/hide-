import os
import sys

API_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "api")
sys.path.insert(0, API_DIR)

from flask import Flask, jsonify, request
from flask_cors import CORS

from handlers import run_compare

app = Flask(__name__)
CORS(app)


@app.route("/api/compare", methods=["POST", "OPTIONS"])
@app.route("/compare", methods=["POST", "OPTIONS"])
def compare():
    if request.method == "OPTIONS":
        return "", 204
    data, status = run_compare(request.get_json(silent=True) or {})
    return jsonify(data), status


@app.route("/api/health", methods=["GET"])
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
