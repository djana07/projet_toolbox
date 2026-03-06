from fastapi import FastAPI, HTTPException
from modules import crud
from modules.connect import get_db_session
from models.models import DataItem
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title="Toolbox API")

# Autoriser le frontend
origins = ["*"]  # Pour dev uniquement, en prod restreindre à ton frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/data", response_model=DataItem)
def create_data(item: DataItem):
    with get_db_session() as db:
        return crud.create_item(db, item)

@app.get("/data")
def read_data():
    with get_db_session() as db:
        return crud.get_items(db)