from fastapi import APIRouter, UploadFile, File, Query, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.services.image_service import optimize_image
from app.db.database import SessionLocal 
from app.models.db_pipeline import PipelineDB

router = APIRouter(prefix="/v1")

# ✅ DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/optimize")
async def optimize(
    file: UploadFile = File(...),
    pipeline: str = Query(...),
    db: Session = Depends(get_db)
):
    # ✅ GET pipeline from DB
    pipeline_obj = db.query(PipelineDB).filter(
        PipelineDB.name == pipeline
    ).first()

    if not pipeline_obj:
        return {"error": "Pipeline not found"}

    buffer = await optimize_image(file, pipeline_obj)

    return StreamingResponse(
        buffer,
        media_type="image/jpeg",
        headers={"Content-Disposition": "attachment; filename=optimized.jpg"}
    )
