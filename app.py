from flask import Flask
import socket

app = Flask(__name__)

@app.route("/")
def home():
    pod_name = socket.gethostname()
    return f"<h2>Hello from MLOps Flask App</h2><p>Pod: {pod_name}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)