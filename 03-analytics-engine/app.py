
from flask import Flask, request, jsonify
from datetime import datetime, timezone
import redis
import math

app = Flask(__name__)

# Connect to Redis running in Ubuntu
redis_client = redis.Redis(
    host="127.0.0.1",
    port=6379,
    decode_responses=True,
    socket_connect_timeout=3
)

ANALYTICS_PREFIX = "streamsphere:analytics:"
TOTAL_EVENTS_KEY = "streamsphere:total_events"


def get_video_stats(video_id):
    data = redis_client.hgetall(ANALYTICS_PREFIX + video_id)

    if not data:
        return None

    return {
        "views": int(data.get("views", 0)),
        "likes": int(data.get("likes", 0)),
        "watch_time": float(data.get("watch_time", 0))
    }


@app.route("/")
def home():
    return jsonify({
        "project": "StreamSphere",
        "module": "Real-Time User Analytics Engine",
        "status": "Running"
    })


@app.route("/event", methods=["POST"])
def receive_event():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON body required"}), 400

    video_id = data.get("video_id")
    event_type = data.get("event_type")

    if not isinstance(video_id, str) or not video_id.strip():
        return jsonify({"error": "Valid video_id required"}), 400

    video_id = video_id.strip()

    if event_type not in ["view", "like", "watch_time"]:
        return jsonify({"error": "Invalid event type"}), 400

    watch_seconds = 0

    if event_type == "watch_time":
        try:
            watch_seconds = float(data.get("seconds", 0))
        except (TypeError, ValueError):
            return jsonify({"error": "Invalid watch time"}), 400

        if not math.isfinite(watch_seconds) or not 0 < watch_seconds <= 86400:
            return jsonify({
                "error": "Watch time must be between 0 and 86400 seconds"
            }), 400

    video_key = ANALYTICS_PREFIX + video_id

    # Update video statistics and event count atomically
    with redis_client.pipeline(transaction=True) as pipe:
        if event_type == "view":
            pipe.hincrby(video_key, "views", 1)

        elif event_type == "like":
            pipe.hincrby(video_key, "likes", 1)

        elif event_type == "watch_time":
            pipe.hincrbyfloat(video_key, "watch_time", watch_seconds)

        pipe.incr(TOTAL_EVENTS_KEY)
        pipe.execute()

    return jsonify({
        "message": "Event processed successfully",
        "video_id": video_id,
        "event_type": event_type,
        "video_analytics": get_video_stats(video_id),
        "total_events": int(redis_client.get(TOTAL_EVENTS_KEY) or 0),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 201


@app.route("/analytics")
def get_analytics():
    videos = {}

    for key in redis_client.scan_iter(match=ANALYTICS_PREFIX + "*"):
        video_id = key[len(ANALYTICS_PREFIX):]
        videos[video_id] = get_video_stats(video_id)

    return jsonify({
        "total_events": int(redis_client.get(TOTAL_EVENTS_KEY) or 0),
        "videos": videos
    })


@app.route("/analytics/<video_id>")
def video_analytics(video_id):
    stats = get_video_stats(video_id)

    if stats is None:
        return jsonify({"error": "Video not found"}), 404

    return jsonify({
        "video_id": video_id,
        "analytics": stats
    })


@app.route("/trending")
def trending():
    ranked_videos = []

    for key in redis_client.scan_iter(match=ANALYTICS_PREFIX + "*"):
        video_id = key[len(ANALYTICS_PREFIX):]
        stats = get_video_stats(video_id)

        if stats is None:
            continue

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

    return jsonify({"trending_videos": ranked_videos})


@app.route("/health")
def health():
    try:
        redis_client.ping()

        return jsonify({
            "status": "UP",
            "redis": "CONNECTED",
            "total_events": int(redis_client.get(TOTAL_EVENTS_KEY) or 0),
            "service": "Analytics Engine"
        })

    except redis.RedisError:
        return jsonify({
            "status": "DOWN",
            "redis": "DISCONNECTED",
            "service": "Analytics Engine"
        }), 503


if __name__ == "__main__":
    app.run(debug=True, port=5003)

