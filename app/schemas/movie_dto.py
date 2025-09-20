from pydantic import BaseModel
from typing import List
from datetime import datetime


class Persona(BaseModel):
    name: str
    type: str  # lead, actor, producer, director


class MovieDto(BaseModel):
    name: str
    persona: List[Persona] = []
    movie_type: str
    last_updated: datetime = None
