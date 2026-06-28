# 🛣️ SmartRoad - Pothole Detection & Depth Estimation System

A comprehensive AI-powered system for detecting and analyzing potholes in road images using **YOLOv8 segmentation** and **MiDaS depth estimation**. The system provides real-time pothole detection, depth analysis, and cost estimation through both REST API and web interface.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green)
![React](https://img.shields.io/badge/React-19+-61DAFB)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🎯 Features

- **Pothole Detection**: YOLOv8 segmentation model for accurate pothole localization
- **Depth Estimation**: MiDaS-based depth map generation for relative pothole depth
- **API Backend**: FastAPI server with image upload and database capabilities
- **Web UI**: React-based frontend with map integration (Leaflet)
- **Database**: SQLite for storing detection records and results
- **Cost Estimation**: Calculate repair costs based on pothole severity
- **Postprocessing**: Intelligent filtering and mask merging to reduce false positives

---

## 📂 Project Structure

```
SmartRoad/
├── backend/              # Python FastAPI backend
│   ├── api/              # FastAPI endpoints
│   ├── services/         # Core detection pipeline
│   │   ├── pipeline.py   # Main orchestration
│   │   ├── detection.py  # YOLO detection service
│   │   ├── depth.py      # MiDaS depth estimation
│   │   ├── postprocess.py# Post-processing logic
│   │   └── cost.py       # Cost estimation
│   ├── models/           # ML models directory
│   │   └── midas/        # MiDaS depth model
│   ├── database/         # SQLite utilities
│   ├── utils/            # Helper functions
│   ├── requirements/     # Dependency specifications
│   ├── config.py         # Global configuration
│   ├── .env.example      # Environment template
│   └── README.md         # Backend documentation
│
├── frontend/             # React + Vite frontend
│   ├── src/              # React components & pages
│   ├── public/           # Static assets
│   ├── package.json      # Dependencies
│   ├── vite.config.js    # Vite configuration
│   ├── .env.example      # Environment template
│   └── README.md         # Frontend documentation
│
├── .gitignore            # Git exclusions
├── README.md             # This file
└── CONTRIBUTING.md       # Contribution guidelines
```

---

## 🚀 Quick Start

### Prerequisites
- **Python**: 3.10 or higher
- **Node.js**: 16 or higher
- **Git**: For version control

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate virtual environment:
   - **Windows (PowerShell)**:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   - **Linux/macOS**:
   ```bash
   source .venv/bin/activate
   ```

4. Install dependencies:
```bash
pip install -r requirements/base.txt
```

5. Configure environment variables:
```bash
cp .env.example .env
```

6. Download MiDaS weights (automatic on first run, requires internet):
```bash
python -c "import torch; torch.hub.load('intel-isl/midas', 'midas_v21_small')"
```

7. Start the FastAPI server:
```bash
python -m uvicorn api.app:app --reload
```
The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Configure environment variables:
```bash
cp .env.example .env.local
```

4. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

---

## 📡 API Endpoints

### POST `/upload`
Upload an image for pothole detection.

**Request**:
```bash
curl -X POST "http://localhost:8000/upload" \
  -F "file=@image.jpg"
```

**Response**:
```json
{
  "status": "success",
  "image_id": "uuid",
  "detections": [
    {
      "id": 1,
      "confidence": 0.95,
      "area": 1234,
      "depth": 0.045,
      "estimated_cost": 150.00,
      "coordinates": [...]
    }
  ]
}
```

### GET `/records`
Retrieve all detection records from database.

### DELETE `/records`
Clear all records from database.

---

## 🔧 Configuration

Edit `backend/config.py` to adjust:
- Detection confidence thresholds
- Minimum pothole area filters
- Depth estimation parameters
- Cost calculation factors
- Output directory paths

---

## 📊 Model Information

- **Detection Model**: YOLOv8 Segmentation (`best.pt`)
- **Depth Model**: MiDaS v2.1 Small (Intel ISL)
- **Database**: SQLite3

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 📧 Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

## 🙏 Acknowledgments

- YOLOv8 by Ultralytics
- MiDaS by Intel ISL
- FastAPI community
- React and Vite communities

---

**Last Updated**: May 26, 2026
