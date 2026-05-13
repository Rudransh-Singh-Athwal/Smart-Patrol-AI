from fastapi import FastAPI
from database import engine
import models
from routes.violations import router as violation_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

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

app.mount(
    "/evidence",
    StaticFiles(directory="../evidence"),
    name="evidence"
)

# Routes
app.include_router(violation_router)