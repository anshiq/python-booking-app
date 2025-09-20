from pydantic import BaseModel
from datetime import datetime


class TicketDto(BaseModel):
    show_id: str
    seat_number: int
    payment_method: str


class TicketResponseDto(BaseModel):
    seat_number: int
    seat_category: str
    price: int
    show_date: datetime
    description: dict = None
    booked_status: bool
    payment_status: bool
