
from flask import Flask, jsonify, request

app = Flask(__name__)

# Regional video servers
servers = {
    "India": {
        "location": "Mumbai",
        "latency": 30,
        "available": True
    },
    "USA": {
        "location": "New York",
        "latency": 180,
        "available": True
    },
    "Europe": {
        "location": "London",
        "latency": 120,
        "available": True
    }
}


@app.route("/")
def home():
    return jsonify({
        "project": "StreamSphere",
        "module": "Distributed Content Delivery System",
        "status": "Running"
    })


@app.route("/servers")
def get_servers():
    return jsonify(servers)


@app.route("/stream")
def stream_video():
    region = request.args.get("region", "India")

    # Select available server with lowest latency
    available_servers = {
        name: details
        for name, details in servers.items()
        if details["available"]
    }

    if not available_servers:
        return jsonify({"error": "All servers are unavailable"}), 503

    nearest_server = min(
        available_servers,
        key=lambda name: servers[name]["latency"]
    )

    return jsonify({
        "requested_region": region,
        "selected_server": nearest_server,
        "server_location": servers[nearest_server]["location"],
        "latency_ms": servers[nearest_server]["latency"],
        "message": "Video delivered successfully"
    })


@app.route("/health")
def health():
    return jsonify({
        name: "UP" if details["available"] else "DOWN"
        for name, details in servers.items()
    })


# Simulate a regional server failure
@app.route("/simulate-failure/<region>")
def simulate_failure(region):
    if region not in servers:
        return jsonify({"error": "Region not found"}), 404

    servers[region]["available"] = False

    return jsonify({
        "message": f"{region} server is now DOWN",
        "status": "FAILURE SIMULATED"
    })


# Restore a failed regional server
@app.route("/restore/<region>")
def restore_server(region):
    if region not in servers:
        return jsonify({"error": "Region not found"}), 404

    servers[region]["available"] = True

    return jsonify({
        "message": f"{region} server is restored",
        "status": "UP"
    })

if __name__ == "__main__":
    app.run(debug=True, port=5001)
