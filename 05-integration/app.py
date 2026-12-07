
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# URLs of the four StreamSphere modules
SERVICES = {
    "content_delivery": "http://127.0.0.1:5001",
    "video_storage": "http://127.0.0.1:5002",
    "analytics": "http://127.0.0.1:5003",
    "database": "http://127.0.0.1:5004"
}

TIMEOUT = 10


@app.route("/")
def home():
    return jsonify({
        "project": "StreamSphere",
        "module": "API Gateway",
        "port": 5000,
        "status": "running",
        "connected_modules": list(SERVICES.keys())
    })


@app.route("/health")
def health():
    results = {}

    for name, url in SERVICES.items():
        try:
            response = requests.get(
                f"{url}/health",
                timeout=TIMEOUT
            )
            results[name] = {
                "status": "UP" if response.ok else "ERROR",
                "http_code": response.status_code
            }
        except requests.RequestException:
            results[name] = {"status": "DOWN"}

    all_up = all(
        item["status"] == "UP"
        for item in results.values()
    )

    return jsonify({
        "gateway": "UP",
        "overall_status": "UP" if all_up else "PARTIAL",
        "modules": results
    }), 200 if all_up else 503


@app.route("/api/servers")
def get_servers():
    try:
        response = requests.get(
            f"{SERVICES['content_delivery']}/servers",
            timeout=TIMEOUT
        )
        return (response.content, response.status_code,
                {"Content-Type": response.headers.get(
                    "Content-Type", "application/json"
                )})
    except requests.RequestException as error:
        return jsonify({"error": str(error)}), 502


@app.route("/api/videos", methods=["GET"])
def get_videos():
    try:
        response = requests.get(
            f"{SERVICES['database']}/videos",
            timeout=TIMEOUT
        )
        return (response.content, response.status_code,
                {"Content-Type": response.headers.get(
                    "Content-Type", "application/json"
                )})
    except requests.RequestException as error:
        return jsonify({"error": str(error)}), 502


@app.route("/api/analytics/<video_id>")
def get_analytics(video_id):
    try:
        response = requests.get(
            f"{SERVICES['analytics']}/analytics/{video_id}",
            timeout=TIMEOUT
        )
        return (response.content, response.status_code,
                {"Content-Type": response.headers.get(
                    "Content-Type", "application/json"
                )})
    except requests.RequestException as error:
        return jsonify({"error": str(error)}), 502


@app.route("/api/events", methods=["POST"])
def send_event():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "JSON body required"}), 400

    try:
        response = requests.post(
            f"{SERVICES['analytics']}/event",
            json=data,
            timeout=TIMEOUT
        )
        return (response.content, response.status_code,
                {"Content-Type": response.headers.get(
                    "Content-Type", "application/json"
                )})
    except requests.RequestException as error:
        return jsonify({"error": str(error)}), 502


@app.route("/api/stream")
def stream():
    region = request.args.get("region", "India")

    try:
        response = requests.get(
            f"{SERVICES['content_delivery']}/stream",
            params={"region": region},
            timeout=TIMEOUT
        )
        return (response.content, response.status_code,
                {"Content-Type": response.headers.get(
                    "Content-Type", "application/json"
                )})
    except requests.RequestException as error:
        return jsonify({"error": str(error)}), 502


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
