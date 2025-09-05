from pydantic import BaseModel, Field


class Ticket(BaseModel):
    id: str = Field(default=None)
    seat_number: int
    seat_category: str
    price: int
    show_id: str
    booked_by_user_id: str
    status: bool = True
    payment_status: bool = False
    payment_method: str = ""

    class Config:
        populate_by_name = True
