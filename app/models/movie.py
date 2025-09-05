from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class Persona(BaseModel):
    name: str
    type: str  # lead, actor, producer, director


class Movie(BaseModel):
    id: str = Field(default=None)
    name: str
    persona: List[Persona] = []
    movie_type: str
    last_updated: datetime = Field(default_factory=datetime.now)

    class Config:
        populate_by_name = True


class MovieElastic(BaseModel):
    id: str = Field(default=None)
    name: str
    persona: List[Persona] = []
    movie_type: str
    last_updated: datetime = Field(default_factory=datetime.now)

    class Config:
        populate_by_name = True
