from flask import Flask, jsonify
import psutil
from datetime import datetime
import os

os.makedirs("logs", exist_ok=True)

app = Flask(__name__)

@app.route("/")
def health():
    ram = psutil.virtual_memory().percent
    now = datetime.utcnow().isoformat()
    with open("logs/access.log", "a") as f:
        f.write(f"{now} - GET /\n")
    return jsonify({"server_time": now, "ram_percent": ram})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
