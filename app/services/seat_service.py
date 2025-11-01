from typing import Optional

from app.models.seat import Seat
from app.repositories.seat_repository import SeatRepository
from app.config.database import get_db1_database


class SeatService:
    def __init__(self):
        db = get_db1_database()
        self.seat_repository = SeatRepository(db)

    def if_seat_available(self, show_id: str, seat_number: int) -> bool:
        seat = self.seat_repository.find_by_number_and_show_id(show_id, seat_number)
        return seat.get("bookingStatus", False) if seat else False

    def find_by_number_and_show_id(self, show_id: str, seat_number: int) -> Optional[Seat]:
        return self.seat_repository.find_by_number_and_show_id(show_id, seat_number)

    def change_status_of_seat(self, booked: bool, show_id: str, seat_number: int) -> Seat:
        seat = self.seat_repository.find_by_number_and_show_id(show_id, seat_number)
        if seat:
            seat.booking_status = booked
            return self.seat_repository.update(seat)
        return None
