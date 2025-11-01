from typing import List, Optional

from app.models.config import Config
from app.repositories.config_repository import ConfigRepository
from app.schemas.config_dto import ConfigDto
from app.utils.helpers import make_config
from app.config.database import get_db1_database


class ConfigService:
    def __init__(self):
        db = get_db1_database()
        self.config_repository = ConfigRepository(db)

    def get_by_db_type(self, db_type: str) -> List[Config]:
        return self.config_repository.find_by_db_type(db_type)

    def get_by_db_type_and_hash_id(self, db_type: str, hash_id: str) -> Optional[Config]:
        return self.config_repository.find_by_db_type_and_hash_id(db_type, hash_id)

    def set_config(self, config_dto: ConfigDto) -> Config:
        config = make_config(config_dto)
        return self.config_repository.save(config)
