# app.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import Base, engine
import models

# Create tables
Base.metadata.create_all(engine)

app = FastAPI(title="Rural Bus Tracking Backend", version="1.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"],
)



