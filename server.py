import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

README_PATH = os.path.join(os.path.dirname(__file__), "README.md")


@app.route("/health")
def health():
    checks = {}

    try:
        with open(README_PATH, "r") as f:
            f.read(1)
        checks["readme"] = "ok"
    except OSError as e:
        checks["readme"] = f"error: {e}"

    all_ok = all(v == "ok" for v in checks.values())

    payload = {
        "status": "ok" if all_ok else "degraded",
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
        "checks": checks,
    }

    return jsonify(payload), 200 if all_ok else 503


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
