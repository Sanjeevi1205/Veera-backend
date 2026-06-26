from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.models.db_pipeline import PipelineDB

router = APIRouter(prefix="/pipelines")

# ✅ DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ Create pipeline
@router.post("/")
def create_pipeline(pipeline: dict, db: Session = Depends(get_db)):
    new_pipeline = PipelineDB(
        name=pipeline["name"],
        width=pipeline["width"],
        height=pipeline["height"],
        quality=pipeline["quality"]
    )
    db.add(new_pipeline)
    db.commit()
    return {"message": "Pipeline created ✅"}

# ✅ Get pipelines
@router.get("/")
def list_pipelines(db: Session = Depends(get_db)):
    pipelines = db.query(PipelineDB).all()
    return pipelines
