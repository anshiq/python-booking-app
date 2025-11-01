from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user_dto import UserDto
from app.utils.helpers import make_user
from app.exceptions.handlers import PostExceptions, ErrorResults
from app.config.database import get_db1_database, get_db2_database
from app.config.settings import settings
from typing import Optional
import httpx


class UserService:
    def __init__(self):
        self.db1 = get_db1_database()
        self.db2 = get_db2_database()
        self.user_repository_db1 = UserRepository(self.db1)
        self.user_repository_db2 = UserRepository(self.db2)
        self.config_url = settings.config_server_url

    def add_user(self, user_dto: UserDto) -> User:
        if self.if_user_exists(user_dto.email, user_dto.phone_number):
            raise PostExceptions(ErrorResults.USER_ALREADY_EXISTS)

        user = make_user(user_dto)

        user_id = user.id
        user_id_char_sum = sum(ord(c) for c in user_id)
        print(user_id_char_sum)

        hash_id = "test"
        if user_id_char_sum % 2 != 0:
            hash_id = "test2"

        config = self._get_config_by_db_type_and_hash_id("mongo", hash_id)
        if config:
            db_name = config.get("dbName", settings.mongodb_db1_name if hash_id == "test" else settings.mongodb_db2_name)
        else:
            db_name = settings.mongodb_db1_name if hash_id == "test" else settings.mongodb_db2_name

        target_db = self.db1 if hash_id == "test" else self.db2
        user_repo = UserRepository(target_db)
        return user_repo.save(user)

    def _get_config_by_db_type_and_hash_id(self, db_type: str, hash_id: str) -> Optional[dict]:
        try:
            response = httpx.get(f"{self.config_url}/config/{db_type}/{hash_id}", timeout=5)
            if response.status_code == 200:
                return response.json()
        except Exception:
            pass
        return None

    def if_user_exists(self, email: str, phone_number: str) -> bool:
        user = self.user_repository_db1.if_user_exists(email, phone_number)
        user2 = self.user_repository_db2.if_user_exists(email, phone_number)
        return user is not None or user2 is not None

    def find_user(self, user_id: str) -> Optional[User]:
        user = self.user_repository_db1.find_by_id(user_id)
        if user is None:
            user = self.user_repository_db2.find_by_id(user_id)
        return user
