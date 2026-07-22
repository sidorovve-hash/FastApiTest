from pydantic import BaseModel, Field, ConfigDict

class SBookAdd(BaseModel):
    title: str = Field(max_length=300)
    author: str = Field(min_length=5, max_length=40)
    year: int = Field(..., ge = 10, le = 100)
    pages: int = Field(..., ge = 10)
    is_read: bool = False

class SBook(SBookAdd):
    id: int
    model_config = ConfigDict(from_attributes=True)