from app.models.theatre import Theatre
from app.repositories.theatre_repository import TheatreRepository
from app.schemas.theatre_dto import TheatreDto
from app.utils.helpers import make_theatre
from app.config.database import get_db1_database


class TheatreService:
    def __init__(self):
        db = get_db1_database()
        self.theatre_repository = TheatreRepository(db)

    def add_theatre(self, theatre_dto: TheatreDto) -> Theatre:
        theatre = make_theatre(theatre_dto)
        return self.theatre_repository.save(theatre)

    def find_by_id(self, theatre_id: str) -> Theatre:
        return self.theatre_repository.find_by_id(theatre_id)

    def find_all(self) -> list:
        return self.theatre_repository.find_all()
