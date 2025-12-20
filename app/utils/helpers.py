import uuid
from datetime import datetime
from typing import List

from app.models.movie import Movie, MovieElastic
from app.models.theatre import Theatre
from app.models.screen import Screen
from app.models.show import Show
from app.models.seat import Seat
from app.models.ticket import Ticket
from app.models.user import User
from app.models.config import Config
from app.schemas.movie_dto import MovieDto, Persona
from app.schemas.theatre_dto import TheatreDto
from app.schemas.screen_dto import ScreenDto
from app.schemas.show_dto import ShowDto
from app.schemas.ticket_dto import TicketDto, TicketResponseDto
from app.schemas.user_dto import UserDto
from app.schemas.config_dto import ConfigDto
from app.schemas.all_movie_shows import AllMovieShows
from app.middleware.user_context import UserContext


def make_movie_elastic(movie_dto: MovieDto) -> MovieElastic:
    return MovieElastic(
        id=str(uuid.uuid4()),
        name=movie_dto.name,
        persona=[Persona(name=p.name, type=p.type) for p in movie_dto.persona],
        movie_type=movie_dto.movie_type,
        last_updated=movie_dto.last_updated or datetime.now()
    )


def make_movie(movie_elastic: MovieElastic) -> Movie:
    return Movie(
        id=movie_elastic.id,
        name=movie_elastic.name,
        persona=movie_elastic.persona,
        movie_type=movie_elastic.movie_type,
        last_updated=movie_elastic.last_updated
    )


def movie_to_movie_elastic(movie: Movie) -> MovieElastic:
    return MovieElastic(
        id=movie.id,
        name=movie.name,
        persona=movie.persona,
        movie_type=movie.movie_type,
        last_updated=movie.last_updated
    )


def make_show(show_dto: ShowDto) -> Show:
    return Show(
        id=str(uuid.uuid4()),
        start_time=show_dto.start_time,
        end_time=show_dto.end_time,
        movie_id=show_dto.movie_id,
        theatre_id=show_dto.theatre_id,
        screen_id=show_dto.screen_id,
        seat_type=show_dto.seat_type,
        seat_marking=show_dto.seat_marking
    )


def make_theatre(theatre_dto: TheatreDto) -> Theatre:
    return Theatre(
        id=str(uuid.uuid4()),
        name=theatre_dto.name,
        location=theatre_dto.location,
        city=theatre_dto.city
    )


def make_screen(screen_dto: ScreenDto) -> Screen:
    return Screen(
        id=str(uuid.uuid4()),
        name=screen_dto.name,
        theatre_id=screen_dto.theatre_id
    )


def make_ticket(ticket_dto: TicketDto, price: int, seat: Seat) -> Ticket:
    return Ticket(
        id=str(uuid.uuid4()),
        seat_number=ticket_dto.seat_number,
        seat_category=seat.seat_type,
        price=price,
        show_id=ticket_dto.show_id,
        booked_by_user_id=UserContext.get_user_thread_id() or "",
        status=True,
        payment_status=True,
        payment_method=ticket_dto.payment_method
    )


def make_ticket_response(ticket: Ticket, show: Show, all_movie_shows: AllMovieShows) -> TicketResponseDto:
    return TicketResponseDto(
        seat_number=ticket.seat_number,
        seat_category=ticket.seat_category,
        price=ticket.price,
        show_date=show.start_time,
        description=all_movie_shows.model_dump(),
        booked_status=ticket.status,
        payment_status=ticket.payment_status
    )


def make_user(user_dto: UserDto) -> User:
    return User(
        id=str(uuid.uuid4()),
        name=user_dto.name,
        age=user_dto.age,
        phone_number=user_dto.phone_number,
        email=user_dto.email,
        password=user_dto.password
    )


def make_config(config_dto: ConfigDto) -> Config:
    return Config(
        id=f"{config_dto.db_name}_{config_dto.hash_id}",
        hash_id=config_dto.hash_id,
        db_name=config_dto.db_name,
        db_type=config_dto.db_type,
        user_name=config_dto.user_name,
        password=config_dto.password,
        host=config_dto.host
    )


def make_all_movie_shows(movie_elastic: MovieElastic, theatre: Theatre, screen: Screen) -> AllMovieShows:
    return AllMovieShows(
        movie_name=movie_elastic.name,
        persona=movie_elastic.persona,
        movie_type=movie_elastic.movie_type,
        theatre_name=theatre.name,
        theatre_location=theatre.location,
        theatre_city=theatre.city,
        screen=screen.name
    )


def compare_time(date_string: str, curr_time: str) -> bool:
    try:
        date = datetime.fromisoformat(date_string)
        now = datetime.fromisoformat(curr_time)
        return date.is_before(now)
    except Exception:
        return False
