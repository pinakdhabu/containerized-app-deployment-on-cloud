import psutil
import datetime
import os
from flask import jsonify

def register_routes(app):
    @app.route("/")
    def health():
        ram = psutil.virtual_memory().percent
        now = datetime.datetime.utcnow().isoformat()
        # Log every access
        log_path = os.path.join("logs", "access.log")
        with open(log_path, "a") as f:
            f.write(f"{now} - GET /\\n")
        return jsonify({"server_time": now, "ram_percent": ram})
