from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from database import create_db_and_tables



app = FastAPI(
    title="Secure Photo Gallery API",
    description="A secure API for managing personal photos.",
    version="0.1.0",
    openapi_tags=[
        {
            "name": "Authentication",
            "description": "Authentication endpoints",
        },

    ]   
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files directory for serving media files
app.mount("/media", StaticFiles(directory="media"), name="media")

@app.on_event("startup")
def startup_event():
    create_db_and_tables()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Secure Photo Gallery API!"}
