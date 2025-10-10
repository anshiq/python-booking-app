from pymongo.database import Database
from typing import List, Optional

from app.models.config import Config


class ConfigRepository:
    def __init__(self, db: Database):
        self.collection = db["config"]

    def save(self, config: Config) -> Config:
        config_dict = config.model_dump(by_alias=True, exclude_none=True)
        if "_id" not in config_dict and "id" in config_dict:
            config_dict["_id"] = config_dict.pop("id")
        self.collection.save(config_dict)
        return config

    def find_by_id(self, config_id: str) -> Optional[Config]:
        doc = self.collection.find_one({"_id": config_id})
        if doc:
            doc["id"] = doc.pop("_id")
            return Config(**doc)
        return None

    def find_by_db_type(self, db_type: str) -> List[Config]:
        docs = self.collection.find({"dbType": db_type})
        configs = []
        for doc in docs:
            doc["id"] = doc.pop("_id")
            configs.append(Config(**doc))
        return configs

    def find_by_db_type_and_hash_id(self, db_type: str, hash_id: str) -> Optional[Config]:
        doc = self.collection.find_one({"id": f"{db_type}_{hash_id}"})
        if doc:
            doc["id"] = doc.pop("_id")
            return Config(**doc)
        return None
