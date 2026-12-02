import os
import socket
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def hello():
    return jsonify(
        message="Hello, World from EKS!",
        hostname=socket.gethostname(),   # shows the pod name when running in k8s
        version=os.getenv("APP_VERSION", "1.0.0"),
    )


@app.route("/health")
def health():
    return jsonify(status="ok"), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)