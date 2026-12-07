
from flask import Flask, request, jsonify, send_file
from pathlib import Path
import hashlib
import shutil

app = Flask(__name__)

# Storage directories
BASE_DIR = Path(__file__).parent
STORAGE_DIR = BASE_DIR / "storage_nodes"

NODES = {
    "Node1": STORAGE_DIR / "node1",
    "Node2": STORAGE_DIR / "node2",
    "Node3": STORAGE_DIR / "node3"
}

# Create storage folders automatically
for folder in NODES.values():
    folder.mkdir(parents=True, exist_ok=True)

# Track storage node availability
node_status = {
    "Node1": True,
    "Node2": True,
    "Node3": True
}

# Calculate SHA-256 checksum
def calculate_checksum(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


@app.route("/")
def home():
    return jsonify({
        "project": "StreamSphere",
        "module": "Fault-Tolerant Video Storage",
        "status": "Running"
    })


# Upload video and replicate it
@app.route("/upload", methods=["POST"])
def upload_video():

    if "video" not in request.files:
        return jsonify({"error": "No video file provided"}), 400

    video = request.files["video"]

    if not video.filename:
        return jsonify({"error": "Please select a video"}), 400

    filename = Path(video.filename).name

    if filename in ("", ".", ".."):
        return jsonify({"error": "Invalid filename"}), 400

    available_nodes = [
        name for name in NODES if node_status[name]
    ]

    if not available_nodes:
        return jsonify({"error": "All storage nodes are DOWN"}), 503

    # Save one temporary copy
    temp_file = STORAGE_DIR / filename
    video.save(str(temp_file))

    checksum = calculate_checksum(temp_file)

    replicated_nodes = []

    # Replicate to every available node
    for name in available_nodes:
        destination = NODES[name] / filename
        shutil.copy2(temp_file, destination)

        replicated_nodes.append(name)

    temp_file.unlink()

    return jsonify({
        "message": "Video uploaded successfully",
        "filename": filename,
        "replicated_nodes": replicated_nodes,
        "replica_count": len(replicated_nodes),
        "sha256_checksum": checksum
    })


# Check storage node health
@app.route("/health")
def health():
    return jsonify({
        name: "UP" if status else "DOWN"
        for name, status in node_status.items()
    })


# Simulate storage node failure
@app.route("/fail/<node>")
def fail_node(node):

    if node not in node_status:
        return jsonify({"error": "Node not found"}), 404

    node_status[node] = False

    return jsonify({
        "message": f"{node} is DOWN",
        "status": node_status
    })


# Restore a storage node
@app.route("/restore/<node>", methods=["POST"])
def restore_node(node):

    if node not in node_status:
        return jsonify({"error": "Node not found"}), 404

    node_status[node] = True

    # Synchronize files from a healthy node
    healthy_nodes = [
        name for name in NODES
        if name != node and node_status[name]
    ]

    if healthy_nodes:
        source_node = healthy_nodes[0]

        for source_file in NODES[source_node].iterdir():
            if source_file.is_file():
                destination = NODES[node] / source_file.name
                shutil.copy2(source_file, destination)

    return jsonify({
        "message": f"{node} restored and synchronized",
        "status": "UP"
    })


# Retrieve video from any healthy node
@app.route("/download/<filename>")
def download_video(filename):

    filename = Path(filename).name

    for name, folder in NODES.items():

        if node_status[name]:
            video_path = folder / filename

            if video_path.is_file():
                return send_file(
                    str(video_path),
                    as_attachment=True,
                    download_name=filename
                )

    return jsonify({
        "error": "Video unavailable on all healthy nodes"
    }), 404


# List available replicated videos
@app.route("/videos")
def list_videos():

    videos = {}

    for name, folder in NODES.items():
        videos[name] = [
            file.name for file in folder.iterdir()
            if file.is_file()
        ]

    return jsonify(videos)


if __name__ == "__main__":
    app.run(debug=True, port=5002)
