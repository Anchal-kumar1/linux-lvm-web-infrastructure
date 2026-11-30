import socket
import psutil
from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Linux LVM & Server Dashboard</title>
    <meta http-equiv="refresh" content="5">
    <style>
        body { font-family: 'Segoe UI', Arial, sans-serif; background: #0f172a; color: #f8fafc; margin: 40px; }
        .container { max-width: 800px; margin: auto; }
        .header { background: #1e293b; padding: 20px; border-radius: 10px; border-left: 5px solid #38bdf8; margin-bottom: 20px; }
        .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
        .card { background: #1e293b; padding: 20px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.3); }
        .bar-bg { background: #334155; border-radius: 8px; height: 22px; overflow: hidden; margin-top: 10px; }
        .bar-fill { height: 100%; text-align: center; font-size: 12px; line-height: 22px; font-weight: bold; color: #0f172a; }
        .green { background: #4ade80; }
        .yellow { background: #facc15; }
        .red { background: #f87171; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h2>Linux Server & LVM Storage Monitor</h2>
            <p><strong>Hostname:</strong> {{ hostname }} | <strong>OS:</strong> Ubuntu Server (Bridged IP: 192.168.1.35) | <em>Auto-refreshes every 5s</em></p>
        </div>

        <div class="grid">
            <div class="card">
                <h3>LVM Web Storage (/var/www/html)</h3>
                <p>{{ lvm_used }} GB used of {{ lvm_total }} GB ({{ lvm_percent }}%)</p>
                <div class="bar-bg">
                    <div class="bar-fill {{ 'red' if lvm_percent > 80 else ('yellow' if lvm_percent > 60 else 'green') }}" style="width: {{ lvm_percent }}%;">
                        {{ lvm_percent }}%
                    </div>
                </div>
            </div>

            <div class="card">
                <h3>Root OS Partition (/)</h3>
                <p>{{ root_used }} GB used of {{ root_total }} GB ({{ root_percent }}%)</p>
                <div class="bar-bg">
                    <div class="bar-fill {{ 'red' if root_percent > 80 else ('yellow' if root_percent > 60 else 'green') }}" style="width: {{ root_percent }}%;">
                        {{ root_percent }}%
                    </div>
                </div>
            </div>

            <div class="card">
                <h3>CPU Utilization</h3>
                <p>Active Load: {{ cpu_percent }}%</p>
                <div class="bar-bg">
                    <div class="bar-fill green" style="width: {{ cpu_percent }}%;">{{ cpu_percent }}%</div>
                </div>
            </div>

            <div class="card">
                <h3>Memory (RAM) Usage</h3>
                <p>{{ ram_used }} GB used of {{ ram_total }} GB ({{ ram_percent }}%)</p>
                <div class="bar-bg">
                    <div class="bar-fill green" style="width: {{ ram_percent }}%;">{{ ram_percent }}%</div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
"""

@app.route("/")
def homefun():
    hostname = socket.gethostname()
    lvm = psutil.disk_usage('/var/www/html')
    root = psutil.disk_usage('/')
    ram = psutil.virtual_memory()
    cpu = psutil.cpu_percent(interval=0.5)

    return render_template_string(
        HTML_TEMPLATE,
        hostname=hostname,
        lvm_used=round(lvm.used / (1024**3), 2),
        lvm_total=round(lvm.total / (1024**3), 2),
        lvm_percent=lvm.percent,
        root_used=round(root.used / (1024**3), 2),
        root_total=round(root.total / (1024**3), 2),
        root_percent=root.percent,
        cpu_percent=cpu,
        ram_used=round(ram.used / (1024**3), 2),
        ram_total=round(ram.total / (1024**3), 2),
        ram_percent=ram.percent
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
