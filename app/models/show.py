from pydantic import BaseModel, Field
from typing import List
from datetime import datetime


class SeatType(BaseModel):
    type: str
    price: int


class Show(BaseModel):
    id: str = Field(default=None)
    start_time: datetime
    end_time: datetime
    movie_id: str
    theatre_id: str
    screen_id: str
    seat_type: List[SeatType] = []
    seat_marking: List[int] = []

    class Config:
        populate_by_name = True
