from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response

from app.routes import optimize, pipeline, ai, auth

from app.db.database import engine

from app.models.db_pipeline import PipelineDB
from app.models.user_model import User


# ==========================================
# CREATE DATABASE TABLES
# ==========================================

PipelineDB.metadata.create_all(bind=engine)
User.metadata.create_all(bind=engine)


# ==========================================
# FASTAPI APP
# ==========================================

app = FastAPI(
    title="Veera AI",
    version="1.0.0"
)


# ==========================================
# CORS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# PREFLIGHT OPTIONS
# ==========================================

@app.options("/{rest_of_path:path}")
async def preflight_handler(request: Request):
    return Response(status_code=200)


# ==========================================
# ROUTES
# ==========================================

app.include_router(optimize.router)
app.include_router(pipeline.router)
app.include_router(ai.router)
app.include_router(auth.router)


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/")
def root():
    return {
        "message": "Veera AI running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }