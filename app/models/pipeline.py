from pydantic import BaseModel

class Pipeline(BaseModel):
    name: str
    width: int
    height: int
    quality: int
