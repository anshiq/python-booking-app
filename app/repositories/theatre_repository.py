from pymongo.database import Database
from typing import List, Optional

from app.models.theatre import Theatre


class TheatreRepository:
    def __init__(self, db: Database):
        self.collection = db["theatre"]

    def save(self, theatre: Theatre) -> Theatre:
        theatre_dict = theatre.model_dump(by_alias=True, exclude_none=True)
        if "_id" not in theatre_dict and "id" in theatre_dict:
            theatre_dict["_id"] = theatre_dict.pop("id")
        self.collection.save(theatre_dict)
        return theatre

    def find_by_id(self, theatre_id: str) -> Optional[Theatre]:
        doc = self.collection.find_one({"_id": theatre_id})
        if doc:
            doc["id"] = doc.pop("_id")
            return Theatre(**doc)
        return None

    def find_all(self) -> List[Theatre]:
        docs = self.collection.find()
        theatres = []
        for doc in docs:
            doc["id"] = doc.pop("_id")
            theatres.append(Theatre(**doc))
        return theatres
