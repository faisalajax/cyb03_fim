import os
import subprocess
from flask import Flask, render_template, redirect, request, url_for

app = Flask(__name__)

LOG_FILE = "/mnt/hgfs/Project.pak.aan/cyb03_fim/data/fim_events.log"

def read_logs():
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            lines = f.readlines()
            return [line.strip() for line in reversed(lines)]
    return []

@app.route("/")
def index():
    logs = read_logs()
    return render_template("index.html", logs=logs)

@app.route("/check")
def check():
    try:
        output = subprocess.check_output(
            ["python3", "fim_core.py", "--check"], 
            stderr=subprocess.STDOUT, 
            text=True
        )
    except subprocess.CalledProcessError as e:
        output = e.output
    
    logs = read_logs()
    return render_template("index.html", logs=logs, check_result=output)

@app.route("/init")
def init_baseline():
    try:
        output = subprocess.check_output(
            ["python3", "fim_core.py", "--init"], 
            stderr=subprocess.STDOUT, 
            text=True
        )
    except subprocess.CalledProcessError as e:
        output = e.output
        
    logs = read_logs()
    return render_template("index.html", logs=logs, check_result=output)

if __name__ == "__main__":
    print("[*] Menjalankan Dashboard FIM di http://127.0.0.1:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
