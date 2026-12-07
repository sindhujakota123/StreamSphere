# StreamSphere - Distributed Video Streaming System



## 1. Project Overview



StreamSphere is a distributed video streaming system designed to demonstrate video storage, replication, regional content delivery, analytics, database management, and service integration.



The project consists of five modules connected through a central API Gateway.



## 2. Technologies Used



\- Python

\- Flask

\- SQLite

\- Redis

\- SQL

\- Requests

\- PowerShell



## 3. Project Structure



```text

StreamSphere/

â”‚

â”œâ”€â”€ 01-content-delivery/

â”‚   â”œâ”€â”€ app.py

â”‚   â””â”€â”€ requirements.txt

â”‚

â”œâ”€â”€ 02-video-storage/

â”‚   â”œâ”€â”€ app.py

â”‚   â”œâ”€â”€ requirements.txt

â”‚   â””â”€â”€ storage\_nodes/

â”‚       â”œâ”€â”€ node1/

â”‚       â”œâ”€â”€ node2/

â”‚       â””â”€â”€ node3/

â”‚

â”œâ”€â”€ 03-analytics-engine/

â”‚   â”œâ”€â”€ app.py

â”‚   â”œâ”€â”€ app\_backup.py

â”‚   â””â”€â”€ requirements.txt

â”‚

â”œâ”€â”€ 04-database-design/

â”‚   â”œâ”€â”€ app.py

â”‚   â”œâ”€â”€ database.py

â”‚   â”œâ”€â”€ schema.sql

â”‚   â”œâ”€â”€ streamsphere.db

â”‚   â”œâ”€â”€ README.md

â”‚   â””â”€â”€ requirements.txt

â”‚

â”œâ”€â”€ 05-integration/

â”‚   â”œâ”€â”€ app.py

â”‚   â”œâ”€â”€ README.md

â”‚   â””â”€â”€ requirements.txt

â”‚

â”œâ”€â”€ documentation/

â”œâ”€â”€ demo-video.mp4

â””â”€â”€ README.md

```



## 4. Module Description



### Module 1: Content Delivery



\- Manages regional content delivery servers.

\- Tracks server availability and latency.

\- Selects an available server based on latency.

\- Supports simulated server failure and recovery.



Port: 5001



### Module 2: Video Storage



\- Uploads video files.

\- Replicates uploaded videos across available storage nodes.

\- Generates SHA-256 checksums.

\- Supports video downloads.

\- Simulates storage node failure and recovery.



Port: 5002



### Module 3: Analytics Engine



\- Uses Redis to store video analytics.

\- Tracks views, likes, and watch time.

\- Calculates video popularity scores.

\- Provides trending video information.



Port: 5003



### Module 4: Database Design



\- Uses SQLite for persistent data storage.

\- Maintains video metadata.

\- Stores storage node information.

\- Tracks video replicas and regional servers.



Database tables:



1\. videos

2\. storage\_nodes

3\. video\_replicas

4\. regional\_servers



Port: 5004



### Module 5: Integration - API Gateway



\- Connects all four backend modules.

\- Provides centralized API access.

\- Checks backend health.

\- Provides video, streaming, server, and analytics endpoints.



Port: 5000



## 5. API Endpoints



### API Gateway - Port 5000



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | Gateway information |

| GET | `/health` | Overall system health |

| GET | `/api/servers` | Regional server information |

| GET | `/api/videos` | Video metadata |

| GET | `/api/analytics/<video\_id>` | Video analytics |

| POST | `/api/events` | Submit analytics events |

| GET | `/api/stream` | Select a streaming server |



### Content Delivery - Port 5001



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | Module information |

| GET | `/servers` | List regional servers |

| GET | `/stream` | Select an available server |

| GET | `/health` | Server health |

| GET | `/simulate-failure/<region>` | Simulate regional failure |

| GET | `/restore/<region>` | Restore a regional server |



### Video Storage - Port 5002



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | Module information |

| POST | `/upload` | Upload and replicate a video |

| GET | `/health` | Storage health |

| GET | `/videos` | List stored videos |

| GET | `/download/<filename>` | Download a video |

| GET | `/fail/<node>` | Simulate node failure |

| POST | `/restore/<node>` | Restore a storage node |



### Analytics - Port 5003



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | Module information |

| POST | `/event` | Record an event |

| GET | `/analytics` | Overall analytics |

| GET | `/analytics/<video\_id>` | Video-specific analytics |

| GET | `/trending` | Trending videos |

| GET | `/health` | Analytics health |



### Database - Port 5004



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | Module information |

| GET/POST | `/videos` | Retrieve or create video metadata |

| GET | `/videos/<video\_id>` | Retrieve a video |

| GET/POST | `/nodes` | Retrieve or create storage nodes |

| GET | `/replicas` | Retrieve replica records |

| GET | `/regional-servers` | Retrieve regional server records |

| GET | `/health` | Database health |



### Create and activate the virtual environment

From the project root, run:

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1



## 7. Running the Project



Run each application in a separate PowerShell terminal from the project root.



```powershell

python .\\01-content-delivery\\app.py

```



```powershell

python .\\02-video-storage\\app.py

```



```powershell

python .\\03-analytics-engine\\app.py

```



```powershell

python .\\04-database-design\\app.py

```



```powershell

python .\\05-integration\\app.py

```



The API Gateway runs on port 5000.



Open this address in a browser:



http://127.0.0.1:5000/



## 8. Testing and Results



The following tests were performed:



1\. All five Flask applications started successfully.

2\. Redis connectivity was verified.

3\. API Gateway health check reported all backend modules as UP.

4\. Regional server information was retrieved successfully.

5\. Video metadata was retrieved through the Gateway.

6\. Analytics view events were submitted successfully.

7\. Video replication across three storage nodes was verified.

8\. Downloaded video checksum was compared with the original.

9\. Storage node failure and recovery were tested.

10\. Regional server failure and failover were tested.

11\. Regional server recovery was verified.

12\. Final overall system health was confirmed as UP.



## 9. Conclusion



StreamSphere demonstrates the major concepts of a distributed video streaming system, including distributed storage, data replication, regional content delivery, analytics, database management, and API integration.



The project was tested locally, and the main application modules and simulated failure-recovery workflows operated successfully.






