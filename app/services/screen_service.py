from app.models.screen import Screen
from app.repositories.screen_repository import ScreenRepository
from app.schemas.screen_dto import ScreenDto
from app.utils.helpers import make_screen
from app.config.database import get_db1_database


class ScreenService:
    def __init__(self):
        db = get_db1_database()
        self.screen_repository = ScreenRepository(db)

    def add_screen(self, screen_dto: ScreenDto) -> Screen:
        screen = make_screen(screen_dto)
        return self.screen_repository.save(screen)

    def find_by_id(self, screen_id: str) -> Screen:
        return self.screen_repository.find_by_id(screen_id)

    def find_all(self) -> list:
        return self.screen_repository.find_all()
