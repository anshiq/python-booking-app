from pydantic import BaseModel, Field


class Seat(BaseModel):
    id: str = Field(default=None)
    seat_number: int
    seat_type: str
    show_id: str
    booking_status: bool = False
    version: int = 0

    class Config:
        populate_by_name = True
