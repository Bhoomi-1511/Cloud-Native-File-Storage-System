
import os
import time
from flask import Flask, request, send_from_directory, jsonify
import logging
import requests

app = Flask(__name__)
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_DIR, exist_ok=True)

STORAGE_SERVICE_URL = os.environ.get("STORAGE_SERVICE_URL", "http://storage:8081")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "no file uploaded"}), 400
    f = request.files["file"]
    if f.filename == "":
        return jsonify({"error": "empty filename"}), 400

    save_path = os.path.join(DATA_DIR, f.filename)
    f.save(save_path)
    size = os.path.getsize(save_path)
    ts = int(time.time())

    try:
        resp = requests.post(
            f"{STORAGE_SERVICE_URL}/record",
            json={"filename": f.filename, "size": size, "timestamp": ts},
            timeout=2.0
        )
        app.logger.info("Recorded metadata: %s", resp.text)
    except Exception as e:
        app.logger.warning("Could not reach storage service: %s", e)

    return jsonify({"message": "uploaded", "filename": f.filename, "size": size}), 201

@app.route("/list", methods=["GET"])
def list_files():
    files = sorted(os.listdir(DATA_DIR))
    return jsonify({"files": files}), 200

@app.route("/download/<path:filename>", methods=["GET"])
def download(filename):
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        return jsonify({"error": "file not found"}), 404
    return send_from_directory(DATA_DIR, filename, as_attachment=True)

@app.route("/delete/<path:filename>", methods=["DELETE"])
def delete(filename):
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        return jsonify({"error": "file not found"}), 404
    os.remove(path)
    return jsonify({"message": "deleted", "filename": filename}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
