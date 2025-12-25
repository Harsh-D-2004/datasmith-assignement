# Context-Aware Multimodal Chat Application

## Abstract
This project is a full-stack agentic chat application that accepts text, files (PDF, images, audio), and URLs, extracts meaningful context, understands the user’s intent, asks follow-up questions when required, and generates structured AI responses.

## Setup

### Backend (FastAPI + Python)
```
1. Clone Repository
   git clone <repo-url>
   cd backend

2. Create Virtual Environment

Windows

python -m venv .venv
.venv\Scripts\activate


macOS / Linux

python3 -m venv .venv
source .venv/bin/activate

3. Install Dependencies
   pip install -r requirements.txt

4. System Dependencies

FFmpeg

Windows:

choco install ffmpeg -y


macOS:

brew install ffmpeg


Linux:

sudo apt install ffmpeg -y

5. Environment Variable
   OPEN_ROUTER_API_KEY=<your_api_key>

6. Run Backend
   uvicorn app:app --reload --port 8000


Backend runs at:

http://localhost:8000
```

### Frontend (React + Vite + TypeScript)

```
1. Navigate to Frontend
   cd frontend

2. Install Dependencies
   npm install

3. Run Frontend
   npm run dev


Frontend runs at:

http://localhost:8080
```

## Architecture

```
User (Browser)
│
▼
Frontend (React + Vite)
│
│  Multipart Form (files + prompt + request_id)
▼
Backend (FastAPI)
│
├── File Extraction Layer
│     ├── PDF / OCR
│     ├── Image OCR
│     ├── Audio (Whisper)
│     └── YouTube Transcript
│
├── In-Memory Cache
│     └── request_id → extracted context
│
├── Decision Gate (LLM)
│     ├── FOLLOW_UP → ask clarification
│     └── PROCEED
│
└── Final Analysis (LLM)
```


## Screenshots

![1](screenshots/1.png)

![2](screenshots/2.png)

![3](screenshots/3.png)
