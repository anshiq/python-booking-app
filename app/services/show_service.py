import uuid
from typing import List, Optional

from app.models.show import Show, SeatType
from app.models.seat import Seat
from app.models.movie import MovieElastic
from app.models.theatre import Theatre
from app.models.screen import Screen
from app.repositories.show_repository import ShowRepository
from app.repositories.seat_repository import SeatRepository
from app.repositories.movie_repository import MovieElasticRepository
from app.repositories.theatre_repository import TheatreRepository
from app.repositories.screen_repository import ScreenRepository
from app.schemas.show_dto import ShowDto
from app.schemas.all_movie_shows import AllMovieShows
from app.utils.helpers import make_show, make_all_movie_shows
from app.exceptions.handlers import PostExceptions, ErrorResults
from app.config.database import get_db1_database


class ShowService:
    def __init__(self):
        db = get_db1_database()
        self.show_repository = ShowRepository(db)
        self.seat_repository = SeatRepository(db)
        self.movie_elastic_repository = MovieElasticRepository(db)
        self.theatre_repository = TheatreRepository(db)
        self.screen_repository = ScreenRepository(db)

    def add_show(self, show_dto: ShowDto) -> Show:
        movie_exists = self.movie_elastic_repository.find_by_id(show_dto.movie_id)
        screen_exists = self.screen_repository.find_by_id(show_dto.screen_id)
        theatre_exists = self.theatre_repository.find_by_id(show_dto.theatre_id)

        show = make_show(show_dto)

        if not (movie_exists and screen_exists and theatre_exists):
            return show

        seat_number = 0
        for i, count in enumerate(show_dto.seat_marking):
            for j in range(count):
                seat_number += 1
                seat = Seat(
                    id=str(uuid.uuid4()),
                    seat_number=seat_number,
                    seat_type=show_dto.seat_type[i].type,
                    show_id=show.id,
                    booking_status=False,
                    version=0
                )
                self.seat_repository.save(seat)

        return self.show_repository.save(show)

    def movie_shows(self, movie_id: str) -> List[AllMovieShows]:
        movie = self.movie_elastic_repository.find_by_id(movie_id)
        if not movie:
            raise PostExceptions(ErrorResults.MOVIE_NOT_FOUND)

        shows = self.show_repository.find_by_movie_id(movie_id)
        results = []
        for show in shows:
            movie_el = self.movie_elastic_repository.find_by_id(show.movie_id)
            theatre = self.theatre_repository.find_by_id(show.theatre_id)
            screen = self.screen_repository.find_by_id(show.screen_id)

            if movie_el and theatre and screen:
                all_movie_shows = make_all_movie_shows(movie_el, theatre, screen)
                results.append(all_movie_shows)
        return results

    def find_by_id(self, show_id: str) -> Optional[Show]:
        return self.show_repository.find_by_id(show_id)
