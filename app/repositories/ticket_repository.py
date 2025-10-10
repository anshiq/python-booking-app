from pymongo.database import Database
from typing import List, Optional

from app.models.ticket import Ticket


class TicketRepository:
    def __init__(self, db: Database):
        self.collection = db["ticket"]

    def save(self, ticket: Ticket) -> Ticket:
        ticket_dict = ticket.model_dump(by_alias=True, exclude_none=True)
        if "_id" not in ticket_dict and "id" in ticket_dict:
            ticket_dict["_id"] = ticket_dict.pop("id")
        self.collection.save(ticket_dict)
        return ticket

    def find_by_id(self, ticket_id: str) -> Optional[Ticket]:
        doc = self.collection.find_one({"_id": ticket_id})
        if doc:
            doc["id"] = doc.pop("_id")
            return Ticket(**doc)
        return None

    def find_by_booked_by_user_id(self, user_id: str) -> List[Ticket]:
        docs = self.collection.find({"bookedByUserId": user_id})
        tickets = []
        for doc in docs:
            doc["id"] = doc.pop("_id")
            tickets.append(Ticket(**doc))
        return tickets

    def delete_by_id(self, ticket_id: str):
        self.collection.delete_one({"_id": ticket_id})
