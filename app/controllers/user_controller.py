from fastapi import APIRouter, Depends, Header, HTTPException
from typing import List, Optional

from app.models.user import User
from app.models.movie import Movie, MovieElastic
from app.models.ticket import Ticket
from app.schemas.user_dto import UserDto
from app.schemas.ticket_dto import TicketDto, TicketResponseDto
from app.schemas.config_dto import ConfigDto
from app.schemas.all_movie_shows import AllMovieShows
from app.services.user_service import UserService
from app.services.movie_service import MovieService
from app.services.ticket_service import TicketService
from app.services.show_service import ShowService
from app.services.config_service import ConfigService
from app.middleware.user_context import UserContext

router = APIRouter(prefix="/user", tags=["user"])


def get_user_service():
    return UserService()


def get_movie_service():
    return MovieService()


def get_ticket_service():
    return TicketService()


def get_show_service():
    return ShowService()


def get_config_service():
    return ConfigService()


@router.post("/signup", response_model=User, status_code=200)
def signup(user_dto: UserDto, service: UserService = Depends(get_user_service)):
    return service.add_user(user_dto)


@router.get("/movies", response_model=List[MovieElastic], status_code=200)
def all_movies(service: MovieService = Depends(get_movie_service)):
    return service.all_movies()


@router.get("/find-by-user-id", response_model=Optional[User], status_code=200)
def find_user(
    user_id: Optional[str] = Header(None),
    service: UserService = Depends(get_user_service)
):
    if user_id:
        UserContext.set_user_thread_id(user_id)
        return service.find_user(user_id)
    return None


@router.get("/movie", response_model=List[Movie], status_code=200)
def search_movie(query: str, service: MovieService = Depends(get_movie_service)):
    movie = service.if_movie_present(query)
    if movie:
        return [movie]
    return []


@router.get("/shows", response_model=List[AllMovieShows], status_code=200)
def get_shows(id: str, service: ShowService = Depends(get_show_service)):
    return service.movie_shows(id)


@router.post("/book-tickets", response_model=Ticket, status_code=201)
def book_ticket(
    ticket_dto: TicketDto,
    user_id: Optional[str] = Header(None),
    service: TicketService = Depends(get_ticket_service)
):
    if user_id:
        UserContext.set_user_thread_id(user_id)
    return service.book_ticket(ticket_dto)


@router.get("/tickets", response_model=List[TicketResponseDto], status_code=200)
def all_tickets(
    user_id: Optional[str] = Header(None),
    service: TicketService = Depends(get_ticket_service)
):
    if user_id:
        UserContext.set_user_thread_id(user_id)
    return service.all_tickets(user_id)


@router.delete("/cancel-tickets", status_code=200)
def cancel_ticket(
    id: str,
    user_id: Optional[str] = Header(None),
    service: TicketService = Depends(get_ticket_service)
):
    if user_id:
        UserContext.set_user_thread_id(user_id)
    return service.cancel_ticket(id)


@router.post("/db-config", status_code=201)
def set_config(config_dto: ConfigDto, service: ConfigService = Depends(get_config_service)):
    return service.set_config(config_dto)
