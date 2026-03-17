from flask import Flask, render_template
from sniffer import start_sniffing
from model import train_model
from logger import log_to_csv

app = Flask(__name__)

@app.route("/")
def dashboard():
    df = start_sniffing()
    result = train_model(df)

    total = len(result)
    anomalies = result[result['anomaly'] == -1]

    # Save to CSV
    log_to_csv(result)

    # Alert system
    alert_msg = "⚠️ No Threat Detected"
    if len(anomalies) > 5:
        alert_msg = "🚨 HIGH NETWORK ANOMALY DETECTED!"

    return render_template(
        "dashboard.html",
        total=total,
        anomalies=len(anomalies),
        alert=alert_msg
    )

import os
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)