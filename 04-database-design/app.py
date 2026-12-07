
from flask import Flask, jsonify, request
from database import initialize_database, get_connection

app = Flask(__name__)

# Initialize database
initialize_database()


@app.route("/")
def home():
    return jsonify({
        "project": "StreamSphere",
        "module": "Distributed Database Design",
        "database": "SQLite",
        "status": "Running"
    })


# List all videos
@app.route("/videos", methods=["GET"])
def get_videos():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM videos ORDER BY created_at DESC"
        ).fetchall()

    return jsonify([dict(row) for row in rows])


# Add video metadata
@app.route("/videos", methods=["POST"])
def add_video():
    data = request.get_json(silent=True) or {}

    video_id = data.get("video_id")
    filename = data.get("filename")

    if not video_id or not filename:
        return jsonify({
            "error": "video_id and filename are required"
        }), 400

    try:
        with get_connection() as connection:
            connection.execute(
                """
                INSERT INTO videos
                (video_id, filename, sha256_checksum, size_bytes)
                VALUES (?, ?, ?, ?)
                """,
                (
                    video_id,
                    filename,
                    data.get("sha256_checksum"),
                    data.get("size_bytes", 0)
                )
            )

        return jsonify({
            "message": "Video metadata saved",
            "video_id": video_id
        }), 201

    except Exception as error:
        return jsonify({"error": str(error)}), 400


# Get one video's metadata
@app.route("/videos/<video_id>", methods=["GET"])
def get_video(video_id):
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM videos WHERE video_id = ?",
            (video_id,)
        ).fetchone()

    if row is None:
        return jsonify({"error": "Video not found"}), 404

    return jsonify(dict(row))


# Register a storage node
@app.route("/nodes", methods=["POST"])
def add_node():
    data = request.get_json(silent=True) or {}

    node_name = data.get("node_name")
    node_path = data.get("node_path")

    if not node_name or not node_path:
        return jsonify({
            "error": "node_name and node_path are required"
        }), 400

    try:
        with get_connection() as connection:
            connection.execute(
                """
                INSERT INTO storage_nodes (node_name, node_path)
                VALUES (?, ?)
                """,
                (node_name, node_path)
            )

        return jsonify({"message": "Storage node registered"}), 201

    except Exception as error:
        return jsonify({"error": str(error)}), 400


# List storage nodes
@app.route("/nodes", methods=["GET"])
def get_nodes():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM storage_nodes"
        ).fetchall()

    return jsonify([dict(row) for row in rows])


# List video replicas
@app.route("/replicas", methods=["GET"])
def get_replicas():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM video_replicas"
        ).fetchall()

    return jsonify([dict(row) for row in rows])


# List regional servers
@app.route("/regional-servers", methods=["GET"])
def get_regional_servers():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM regional_servers"
        ).fetchall()

    return jsonify([dict(row) for row in rows])


@app.route("/health")
def health():
    try:
        with get_connection() as connection:
            connection.execute("SELECT 1")

        return jsonify({
            "database": "CONNECTED",
            "status": "UP"
        })

    except Exception:
        return jsonify({
            "database": "DISCONNECTED",
            "status": "DOWN"
        }), 503


if __name__ == "__main__":
    app.run(debug=True, port=5004)
