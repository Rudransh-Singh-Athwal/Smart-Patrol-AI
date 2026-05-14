import os
from fastapi import FastAPI
from database import engine
import models
from routes.violations import router as violation_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi import WebSocket
from websocket_manager import manager
import services.cloudinary_service as cloudinary_service

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

EVIDENCE_DIR = os.path.join(
    BASE_DIR,
    "evidence"
)

if os.path.exists(EVIDENCE_DIR):

    app.mount(
        "/evidence",
        StaticFiles(directory=EVIDENCE_DIR),
        name="evidence"
    )

# Routes
app.include_router(violation_router)

@app.websocket("/ws")

async def websocket_endpoint(
    websocket: WebSocket
):

    await manager.connect(websocket)

    try:

        while True:

            await websocket.receive_text()

    except:

        manager.disconnect(websocket)