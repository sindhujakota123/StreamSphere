# StreamSphere – Distributed Database Design

## Overview
This module provides a database API for managing StreamSphere video metadata, storage nodes, video replicas, and regional content delivery servers.

## Technologies
- Python
- Flask
- SQLite
- SQL

## Database Tables
1. **videos** – Stores video metadata, checksums, and file sizes.
2. **storage_nodes** – Stores storage node information and availability.
3. **video_replicas** – Tracks replicated video locations.
4. **regional_servers** – Stores regional server locations, latency, and status.

## Features
- Initialize the SQLite database automatically.
- Add and retrieve video metadata.
- Register and list storage nodes.
- Retrieve replica records.
- Retrieve regional server information.
- Check database health.

## Run the Application

From the StreamSphere project root:

```powershell
python .\04-database-design\app.py
```

The API runs at:

http://127.0.0.1:5004

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Module information |
| GET | /health | Database health |
| GET | /videos | List videos |
| POST | /videos | Add video metadata |
| GET | /videos/{video_id} | Retrieve one video |
| GET | /nodes | List storage nodes |
| POST | /nodes | Register a storage node |
| GET | /replicas | List video replicas |
| GET | /regional-servers | List regional servers |

## Verification
- Database initialization successful.
- All four tables created.
- Video metadata insertion successful.
- Video metadata retrieval successful.
- Persistence verified after Flask restart.

## Note
This module currently operates as a standalone database API. Automatic synchronization with the other StreamSphere modules is not yet implemented.