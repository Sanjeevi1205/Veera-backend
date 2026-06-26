from sqlalchemy import Column, Integer, String
from app.db.database import Base


class PipelineDB(Base):
    __tablename__ = "pipelines"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    width = Column(Integer)
    height = Column(Integer)
    quality = Column(Integer)
