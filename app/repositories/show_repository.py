from pymongo.database import Database
from typing import List, Optional

from app.models.show import Show


class ShowRepository:
    def __init__(self, db: Database):
        self.collection = db["show"]

    def save(self, show: Show) -> Show:
        show_dict = show.model_dump(by_alias=True, exclude_none=True)
        if "_id" not in show_dict and "id" in show_dict:
            show_dict["_id"] = show_dict.pop("id")
        self.collection.save(show_dict)
        return show

    def find_by_id(self, show_id: str) -> Optional[Show]:
        doc = self.collection.find_one({"_id": show_id})
        if doc:
            doc["id"] = doc.pop("_id")
            return Show(**doc)
        return None

    def find_all(self) -> List[Show]:
        docs = self.collection.find()
        shows = []
        for doc in docs:
            doc["id"] = doc.pop("_id")
            shows.append(Show(**doc))
        return shows

    def find_by_movie_id(self, movie_id: str) -> List[Show]:
        docs = self.collection.find({"movieId": movie_id})
        shows = []
        for doc in docs:
            doc["id"] = doc.pop("_id")
            shows.append(Show(**doc))
        return shows
