from pymongo.database import Database
from typing import List, Optional

from app.models.screen import Screen


class ScreenRepository:
    def __init__(self, db: Database):
        self.collection = db["screen"]

    def save(self, screen: Screen) -> Screen:
        screen_dict = screen.model_dump(by_alias=True, exclude_none=True)
        if "_id" not in screen_dict and "id" in screen_dict:
            screen_dict["_id"] = screen_dict.pop("id")
        self.collection.save(screen_dict)
        return screen

    def find_by_id(self, screen_id: str) -> Optional[Screen]:
        doc = self.collection.find_one({"_id": screen_id})
        if doc:
            doc["id"] = doc.pop("_id")
            return Screen(**doc)
        return None

    def find_all(self) -> List[Screen]:
        docs = self.collection.find()
        screens = []
        for doc in docs:
            doc["id"] = doc.pop("_id")
            screens.append(Screen(**doc))
        return screens
