# StreamSphere – Module 5: Integration (API Gateway)

## Overview
The API Gateway acts as the central entry point for the StreamSphere distributed video streaming platform. It connects the four independent modules through HTTP requests.

## Architecture

| Module | Port | Responsibility |
|---|---:|---|
| API Gateway | 5000 | Central request routing |
| Content Delivery | 5001 | Regional server selection |
| Video Storage | 5002 | Fault-tolerant video storage |
| Analytics Engine | 5003 | Real-time event tracking |
| Database Design | 5004 | Persistent metadata storage |

## Technologies
- Python
- Flask
- Requests
- REST APIs
- Redis
- SQLite

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Gateway information |
| GET | `/health` | Check module health |
| GET | `/api/servers` | Retrieve regional servers |
| GET | `/api/videos` | Retrieve video metadata |
| GET | `/api/analytics/<video_id>` | Retrieve video analytics |
| POST | `/api/events` | Forward analytics events |
| GET | `/api/stream` | Forward streaming requests |

## Testing Results
- Gateway health check: Passed
- Database metadata retrieval: Passed
- Analytics retrieval: Passed
- Regional server retrieval: Passed
- Streaming request routing: Passed
- Analytics event forwarding: Passed
- Analytics event verification: Passed

## How to Run

Activate the project's virtual environment and run:

`python .\05-integration\app.py`

The gateway starts at:

`http://127.0.0.1:5000`

## Conclusion
Module 5 successfully integrates the four StreamSphere modules through a centralized API Gateway. The tested endpoints demonstrate service communication, request routing, metadata retrieval, and analytics event forwarding.