from pymongo.database import Database
from typing import Optional

from app.models.user import User


class UserRepository:
    def __init__(self, db: Database):
        self.collection = db["user"]

    def save(self, user: User) -> User:
        user_dict = user.model_dump(by_alias=True, exclude_none=True)
        if "_id" not in user_dict and "id" in user_dict:
            user_dict["_id"] = user_dict.pop("id")
        self.collection.save(user_dict)
        return user

    def find_by_id(self, user_id: str) -> Optional[User]:
        doc = self.collection.find_one({"_id": user_id})
        if doc:
            doc["id"] = doc.pop("_id")
            return User(**doc)
        return None

    def if_user_exists(self, email: str, phone_number: str) -> Optional[User]:
        doc = self.collection.find_one({
            "$or": [
                {"email": email},
                {"phoneNumber": phone_number}
            ]
        })
        if doc:
            doc["id"] = doc.pop("_id")
            return User(**doc)
        return None
