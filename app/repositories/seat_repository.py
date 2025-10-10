from pymongo.database import Database
from typing import Optional

from app.models.seat import Seat


class SeatRepository:
    def __init__(self, db: Database):
        self.collection = db["seat"]

    def save(self, seat: Seat) -> Seat:
        seat_dict = seat.model_dump(by_alias=True, exclude_none=True)
        if "_id" not in seat_dict and "id" in seat_dict:
            seat_dict["_id"] = seat_dict.pop("id")
        self.collection.save(seat_dict)
        return seat

    def find_by_id(self, seat_id: str) -> Optional[Seat]:
        doc = self.collection.find_one({"_id": seat_id})
        if doc:
            doc["id"] = doc.pop("_id")
            return Seat(**doc)
        return None

    def find_by_number_and_show_id(self, show_id: str, seat_number: int) -> Optional[Seat]:
        doc = self.collection.find_one({
            "$and": [
                {"showId": show_id},
                {"seatNumber": seat_number}
            ]
        })
        if doc:
            doc["id"] = doc.pop("_id")
            return Seat(**doc)
        return None

    def update(self, seat: Seat) -> Seat:
        seat_dict = seat.model_dump(by_alias=True, exclude_none=True)
        if "_id" not in seat_dict and "id" in seat_dict:
            seat_dict["_id"] = seat_dict.pop("id")
        self.collection.replace_one({"_id": seat_dict["_id"]}, seat_dict)
        return seat
