
from flask import Flask, request, jsonify
from threading import Lock
from collections import defaultdict
from datetime import datetime, timezone

app = Flask(__name__)

# Store analytics data
analytics = defaultdict(lambda: {
    "views": 0,
    "likes": 0,
    "watch_time": 0
})

# Store total events
total_events = 0

# Thread lock protects shared data
data_lock = Lock()


@app.route("/")
def home():
    return jsonify({
        "project": "StreamSphere",
        "module": "Real-Time User Analytics Engine",
        "status": "Running"
    })


# Receive user activity events
@app.route("/event", methods=["POST"])
def receive_event():
    global total_events

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON body required"}), 400

    video_id = data.get("video_id")
    event_type = data.get("event_type")

    if not isinstance(video_id, str) or not video_id.strip():
        return jsonify({"error": "Valid video_id required"}), 400

    if event_type not in ["view", "like", "watch_time"]:
        return jsonify({"error": "Invalid event type"}), 400

    watch_seconds = 0

    if event_type == "watch_time":
        try:
            watch_seconds = float(data.get("seconds", 0))
        except (TypeError, ValueError):
            return jsonify({"error": "Invalid watch time"}), 400

        if not 0 < watch_seconds <= 86400:
            return jsonify({"error": "Watch time must be between 0 and 86400 seconds"}), 400

    # Thread-safe event processing
    global_data = None

    with data_lock:
        if event_type == "view":
            analytics[video_id]["views"] += 1

        elif event_type == "like":
            analytics[video_id]["likes"] += 1

        elif event_type == "watch_time":
            analytics[video_id]["watch_time"] += watch_seconds

        total_events += 1
        global_data = dict(analytics[video_id])

    return jsonify({
        "message": "Event processed successfully",
        "video_id": video_id,
        "event_type": event_type,
        "video_analytics": global_data,
        "total_events": total_events,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 201


# Get analytics for all videos
@app.route("/analytics")
def get_analytics():
    with data_lock:
        return jsonify({
            "total_events": total_events,
            "videos": {
                video_id: dict(stats)
                for video_id, stats in analytics.items()
            }
        })


# Get analytics for one video
@app.route("/analytics/<video_id>")
def video_analytics(video_id):
    with data_lock:
        if video_id not in analytics:
            return jsonify({"error": "Video not found"}), 404

        return jsonify({
            "video_id": video_id,
            "analytics": dict(analytics[video_id])
        })


# Calculate trending videos
@app.route("/trending")
def trending():
    with data_lock:
        ranked_videos = []

        for video_id, stats in analytics.items():
            score = (
                stats["views"] * 1
                + stats["likes"] * 3
                + stats["watch_time"] * 0.1
            )

            ranked_videos.append({
                "video_id": video_id,
                "views": stats["views"],
                "likes": stats["likes"],
                "watch_time": stats["watch_time"],
                "trending_score": round(score, 2)
            })

        ranked_videos.sort(
            key=lambda video: video["trending_score"],
            reverse=True
        )

    return jsonify({
        "trending_videos": ranked_videos
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "UP",
        "total_events": total_events,
        "service": "Analytics Engine"
    })


if __name__ == "__main__":
    app.run(debug=True, port=5003)
