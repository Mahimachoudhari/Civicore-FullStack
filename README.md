# Civicore – AI Powered Smart Governance System

## Overview

Civicore is an AI-powered governance platform that transforms citizen complaints into real-time action.

The platform helps citizens register complaints, send SOS alerts, and track issues while enabling authorities to monitor complaints through an intelligent dashboard.

---

## Features

* AI-based complaint classification
* Priority detection for urgent complaints
* SOS emergency alert system
* Complaint tracking dashboard
* Multilingual complaint support
* Location-based complaint submission
* Modern responsive frontend UI

---

## Tech Stack

### Frontend

* React
* TypeScript
* Vite
* Tailwind CSS
* Shadcn UI

### Backend

* Python
* FastAPI
* Uvicorn

### AI Modules

* Complaint Classification
* Priority Detection
* Duplicate Detection

---

## Project Structure

```bash
Civicore
├── backend
│   ├── ai_models
│   ├── database
│   ├── models
│   ├── routes
│   ├── main.py
│   └── requirements.txt
│
└── frontend
    ├── src
    ├── package.json
    └── vite.config.ts
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/Civicore-FullStack.git
cd Civicore-FullStack
```

---

## Backend Setup

### Create virtual environment

```bash
python -m venv .venv
```

### Activate virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### Install backend dependencies

```bash
pip install -r backend/requirements.txt
```

### Run backend

```bash
uvicorn backend.main:app --reload
```

Backend runs on:

```bash
http://127.0.0.1:8000
```

Swagger docs:

```bash
http://127.0.0.1:8000/docs
```

---

## Frontend Setup

### Move to frontend folder

```bash
cd frontend
```

### Install dependencies

```bash
npm install
```

### Run frontend

```bash
npm run dev
```

Frontend runs on:

```bash
http://localhost:8080
```

---

## API Endpoints

### Submit Complaint

```bash
POST /api/submit-complaint
```

Sample Request:

```json
{
  "user_id": 1,
  "complaint_text": "Street light not working",
  "language": "English",
  "location": "Bhopal"
}
```

---

### SOS Alert

```bash
POST /api/sos-alert
```

Sample Request:

```json
{
  "user_id": 2,
  "emergency_type": "Fire",
  "location": "Budhni"
}
```

---

### Dashboard Stats

```bash
GET /api/dashboard-stats
```

---

## Git Workflow for Team Collaboration

### Push changes

```bash
git add .
git commit -m "updated feature"
git push
```

### Pull latest changes

```bash
git pull
```

---

## Contributors

* Mahima Choudhari
* Team Civicore

---

## Future Enhancements

* Real-time complaint tracking
* Email/SMS notifications
* Geo analytics dashboard
* Admin analytics panel
* Government API integrations

---

## License

This project is built for hackathon purpose.
