# Smart Patrol AI

An AI-powered Intelligent Traffic Monitoring and Violation Detection System built using YOLOv8, FastAPI, PostgreSQL, React, WebSockets, and Cloudinary.

---

# Features

## AI-Based Traffic Monitoring
- Real-time vehicle detection using YOLOv8
- Multi-object tracking using ByteTrack
- Vehicle classification:
  - Car
  - Motorcycle
  - Bus
  - Truck

---

## Traffic Violation Detection

### Red Light Violation Detection
- Detects vehicles crossing stop line during red signal
- Captures violation evidence
- Stores evidence in Cloudinary

### Wrong Lane Detection
- Detects vehicles entering incorrect lanes
- Saves evidence automatically

### Helmet Detection
- Uses pretrained YOLO helmet model
- Detects riders without helmets

### Triple Riding Detection
- Detects more than 2 riders on motorcycles
- Uses rider association logic

---

## OCR-Based License Plate Recognition
- Extracts vehicle number plates using EasyOCR
- Stores plate data in PostgreSQL

---

## Backend System
- FastAPI REST APIs
- PostgreSQL database integration
- Real-time WebSocket updates
- Cloudinary image hosting

---

## Frontend Dashboard
- React + Vite
- TailwindCSS modern UI
- Live violation updates
- Analytics charts
- Search and filtering
- Evidence image viewer

---

# Tech Stack

| Component | Technology |
|---|---|
| AI Detection | YOLOv8 |
| Tracking | ByteTrack |
| Backend | FastAPI |
| Database | PostgreSQL |
| Frontend | React + Vite |
| Styling | TailwindCSS |
| Charts | Recharts |
| OCR | EasyOCR |
| Image Hosting | Cloudinary |
| Deployment | Render + Vercel |

---

# Project Architecture

```text
YOLOv8 Detection
        ↓
Violation Detection Engine
        ↓
Evidence Generation
        ↓
Cloudinary Upload
        ↓
FastAPI Backend
        ↓
PostgreSQL Database
        ↓
WebSocket Broadcast
        ↓
React Dashboard
```

---

# Project Structure

```text
smart-patrol-ai/
│
├── backend/
│   ├── routes/
│   ├── services/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── detection/
│   ├── helmet/
│   ├── lane/
│   ├── ocr/
│   ├── signal/
│   └── violations/
│
├── frontend/
├── models/
├── videos/
├── evidence/
│
├── main.py
├── requirements.txt
└── README.md
```

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/Rudransh-Singh-Athwal/smart-patrol-ai.git
cd smart-patrol-ai
```

---

## 2. Create Virtual Environment

### Windows

```powershell
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### Windows CMD

```cmd
venv\Scripts\activate.bat
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Setup Environment Variables

Create a file named:

```text
.env
```

Add:

```env
POSTGRES_USER=your_username
POSTGRES_PASSWORD=your_password
POSTGRES_HOST=your_host
POSTGRES_PORT=5432
POSTGRES_DB=smart_patrol_ai

CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret
```

---

## 6. Setup PostgreSQL

Create database:

```text
smart_patrol_ai
```

---

## 7. Download Helmet Detection Model

Download pretrained helmet detection weights:

https://huggingface.co/sharathhhhh/safetyHelmet-detection-yolov8/blob/main/best.pt

Save as:

```text
models/best.pt
```

---

# Running The Project

## 1. Start Backend

```bash
cd backend
uvicorn main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

Swagger Docs:

```text
http://127.0.0.1:8000/docs
```

---

## 2. Start Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at:

```text
http://localhost:5173
```

---

## 3. Run AI Detection Pipeline

From project root:

```bash
python main.py
```

---

# Controls

| Key | Action |
|---|---|
| R | Set Signal RED |
| G | Set Signal GREEN |
| Q | Quit Application |

---

# Database Schema

## Violations Table

| Column | Type |
|---|---|
| id | Integer |
| violation_type | String |
| vehicle_id | Integer |
| confidence | Float |
| image_path | String |
| timestamp | String |
| license_plate | String |

---

# Supported Violations

- Red Light Violation
- Wrong Lane Violation
- Helmet Violation
- Triple Riding Violation

---

# API Endpoints

## REST APIs

| Method | Endpoint |
|---|---|
| GET | `/violations` |
| POST | `/violations` |

---

## WebSocket

| Endpoint |
|---|
| `/ws` |

---

# Deployment

## Frontend
- Vercel

## Backend
- Render

## Database
- Render PostgreSQL

---

# Future Improvements

- ANPR optimization
- Traffic density analytics
- Heatmaps
- Speed detection
- Accident detection
- Vehicle re-identification
- Admin authentication
- SMS/Email challan generation
- Mobile application

---

# Demo Workflow

```text
Vehicle Detected
        ↓
Violation Detected
        ↓
Evidence Captured
        ↓
Uploaded To Cloudinary
        ↓
Stored In PostgreSQL
        ↓
Realtime Dashboard Update
```

---

# Author

Rudransh Singh Athwal

---

# License

This project is developed for academic and educational purposes.
