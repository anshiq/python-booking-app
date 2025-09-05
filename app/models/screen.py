from pydantic import BaseModel, Field


class Screen(BaseModel):
    id: str = Field(default=None)
    name: str
    theatre_id: str

    class Config:
        populate_by_name = True
