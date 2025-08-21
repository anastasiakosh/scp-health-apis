import os
import logging
from flask import Flask, request, jsonify
from pythonjsonlogger import jsonlogger

app = Flask(__name__)

# Логи в JSON
logHandler = logging.StreamHandler()
formatter = jsonlogger.JsonFormatter('%(asctime)s %(name)s %(levelname)s %(message)s')
logHandler.setFormatter(formatter)
app.logger.addHandler(logHandler)
app.logger.setLevel(logging.INFO)

@app.route("/")
def hello():
    app.logger.info("Root endpoint was called")
    return jsonify(message="Hello from Cloud Run 🚀")

@app.route("/health")
def health():
    app.logger.info("Health check")
    return jsonify(status="ok")

@app.route("/echo", methods=["POST"])
def echo():
    data = request.json
    app.logger.info("Echo endpoint called", extra={"request": data})
    return jsonify(data)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))  # Cloud Run требует PORT
    app.run(host="0.0.0.0", port=port)

