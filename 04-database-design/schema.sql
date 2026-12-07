
-- StreamSphere Distributed Database Schema

PRAGMA foreign_keys = ON;

-- Store video metadata
CREATE TABLE IF NOT EXISTS videos (
    video_id TEXT PRIMARY KEY,
    filename TEXT NOT NULL,
    sha256_checksum TEXT,
    size_bytes INTEGER DEFAULT 0,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

-- Store information about storage nodes
CREATE TABLE IF NOT EXISTS storage_nodes (
    node_name TEXT PRIMARY KEY,
    node_path TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'UP'
        CHECK (status IN ('UP', 'DOWN'))
);

-- Track video replicas across storage nodes
CREATE TABLE IF NOT EXISTS video_replicas (
    video_id TEXT NOT NULL,
    node_name TEXT NOT NULL,
    replica_path TEXT NOT NULL,
    checksum TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (video_id, node_name),

    FOREIGN KEY (video_id)
        REFERENCES videos(video_id)
        ON DELETE CASCADE,

    FOREIGN KEY (node_name)
        REFERENCES storage_nodes(node_name)
        ON DELETE CASCADE
);

-- Store regional content delivery server information
CREATE TABLE IF NOT EXISTS regional_servers (
    region TEXT PRIMARY KEY,
    location TEXT NOT NULL,
    latency_ms REAL NOT NULL DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'UP'
        CHECK (status IN ('UP', 'DOWN'))
);

-- Indexes for faster lookups
CREATE INDEX IF NOT EXISTS idx_replicas_video
ON video_replicas(video_id);

CREATE INDEX IF NOT EXISTS idx_replicas_node
ON video_replicas(node_name);

