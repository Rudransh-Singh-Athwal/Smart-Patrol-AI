from fastapi import FastAPI

from database import engine

import models

from routes.violations import router as violation_router

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Routes
app.include_router(violation_router)