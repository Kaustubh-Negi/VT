# VT
A Safety Auditor using Edge Computer (NVIDIA Jetson Nano) &amp; Qwen cloud for AI Explainability

Architecutre and Responsibilites
Orchestrator
│
├── Camera Manager
│     ├── Discover cameras
│     ├── Connect/Disconnect
│     ├── Health monitoring
│     └── Frame streaming
│
├── Vision Engine
│     ├── YOLOv8 inference
│     ├── Custom model loading
│     ├── Object tracking
│     └── Event generation
│
├── Local Storage
│     ├── SQLite/PostgreSQL
│     ├── Images
│     ├── Video clips
│     ├── Detection history
│     └── Configuration
│
├── Cloud Sync
│     ├── Internet health
│     ├── Upload queue
│     ├── Retry logic
│     ├── Compression
│     └── Alibaba/Qwen API
│
├── Safety Rules Engine
│     ├── PPE rules
│     ├── Zone rules
│     ├── Forklift rules
│     └── Severity scoring
│
└── Alert Service
      ├── Dashboard
      ├── Email/SMS
      └── Audit reports

| Module    | Technology              |
| --------- | ----------------------- |
| Camera    | OpenCV                  |
| Vision    | YOLOv8 (Ultralytics)    |
| Storage   | SQLite                  |
| Cloud     | Requests/FastAPI client |
| Dashboard | Streamlit or FastAPI    |
| Config    | YAML                    |
| AI        | Qwen Cloud API          |
| Device    | Jetson Orin Nano        |
