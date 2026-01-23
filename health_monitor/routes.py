import psutil
import datetime
import os
from flask import render_template

def register_routes(app):
    @app.route("/")
    def health():
        ram = psutil.virtual_memory()
        cpu = psutil.cpu_percent(interval=1)
        disk = psutil.disk_usage('/')
        now = datetime.datetime.utcnow().isoformat()
        # Log every access
        log_path = os.path.join("logs", "access.log")
        with open(log_path, "a") as f:
            f.write(f"{now} - GET /\n")
        return render_template('index.html', ram=ram, cpu=cpu, disk=disk, time=now)
