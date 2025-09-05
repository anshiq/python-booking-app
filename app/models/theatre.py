from pydantic import BaseModel, Field


class Theatre(BaseModel):
    id: str = Field(default=None)
    name: str
    location: str
    city: str

    class Config:
        populate_by_name = True
