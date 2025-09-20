from pydantic import BaseModel
from typing import List


class Persona(BaseModel):
    name: str
    type: str


class AllMovieShows(BaseModel):
    movie_name: str
    persona: List[Persona] = []
    movie_type: str
    theatre_name: str
    theatre_location: str
    theatre_city: str
    screen: str
