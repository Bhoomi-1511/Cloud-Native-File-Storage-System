
# Cloud-Native File Storage System

A distributed and fault-tolerant **cloud-native file storage system** designed to handle large-scale workloads with high availability and scalability.

## 🚀 Features
- **Distributed storage** with replication-ready architecture for reliability.
- **Backend REST APIs** for file upload, list, download, and delete.
- **Docker + Kubernetes** setup for portability and scale.
- **Monitoring-ready** with structured logs and health endpoints.

## 🛠 Tech Stack
- **Languages:** Go, Python
- **Backend:** Flask (API service), Go (storage metadata service)
- **Containerization:** Docker, Docker Compose
- **Orchestration:** Kubernetes (manifests provided)

## 📂 Project Structure
```
cloud-native-file-storage/
├── backend/          # Flask REST API (file handling)
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── storage/          # Go storage metadata service
│   ├── storage.go
│   ├── go.mod
│   └── Dockerfile
├── docker-compose.yml
├── k8s/              # Kubernetes manifests (edit images before apply)
│   ├── api-deployment.yaml
│   ├── api-service.yaml
│   ├── storage-deployment.yaml
│   └── storage-service.yaml
└── README.md
```

## ⚡ Quick Start (Docker Compose)
1. Build and run both services:
   ```bash
   docker compose up --build
   # API -> http://localhost:5000
   # Storage -> http://localhost:8081/health
   ```

2. Test the API:
   ```bash
   # Upload a file
   echo "hello cloud" > sample.txt
   curl -X POST http://localhost:5000/upload -F "file=@sample.txt"

   # List files
   curl http://localhost:5000/list

   # Download the file
   curl -L http://localhost:5000/download/sample.txt -o downloaded.txt

   # Delete the file
   curl -X DELETE http://localhost:5000/delete/sample.txt
   ```

3. View recorded metadata (from Go service):
   ```bash
   curl http://localhost:8081/records
   ```

## ☸️ Kubernetes (Optional)
- Edit the image names in `k8s/*.yaml` to point to images you've built & pushed
  (e.g., `ghcr.io/Bhoomi-1511/cloud-native-file-storage-api:latest`). Then:
  ```bash
  kubectl apply -f k8s/
  kubectl get svc
  ```

## 🔍 Notes
- The Python API writes files to the `./data` directory (container volume).
- On upload, it calls the Go service to record metadata (`filename`, `size`, `timestamp`).
- If the storage service is unreachable, the API still works and logs a warning.

## 📈 Future Enhancements
- Replication across nodes using object storage (MinIO/S3).
- Authentication and role-based access.
- Persistent storage volumes in K8s with StatefulSets.
