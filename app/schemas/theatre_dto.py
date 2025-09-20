from pydantic import BaseModel


class TheatreDto(BaseModel):
    name: str
    location: str
    city: str
