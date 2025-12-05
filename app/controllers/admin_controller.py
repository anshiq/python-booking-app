from fastapi import APIRouter, Depends, HTTPException
from typing import List

from app.models.movie import Movie
from app.models.theatre import Theatre
from app.models.screen import Screen
from app.models.show import Show
from app.schemas.movie_dto import MovieDto
from app.schemas.theatre_dto import TheatreDto
from app.schemas.screen_dto import ScreenDto
from app.schemas.show_dto import ShowDto
from app.services.movie_service import MovieService
from app.services.theatre_service import TheatreService
from app.services.screen_service import ScreenService
from app.services.show_service import ShowService

router = APIRouter(prefix="/admin", tags=["admin"])


def get_movie_service():
    return MovieService()


def get_theatre_service():
    return TheatreService()


def get_screen_service():
    return ScreenService()


def get_show_service():
    return ShowService()


@router.post("/movie", response_model=Movie, status_code=201)
def add_movie(movie_dto: MovieDto, service: MovieService = Depends(get_movie_service)):
    return service.add_movie(movie_dto)


@router.post("/theatre", response_model=Theatre, status_code=201)
def add_theatre(theatre_dto: TheatreDto, service: TheatreService = Depends(get_theatre_service)):
    return service.add_theatre(theatre_dto)


@router.post("/screen", response_model=Screen, status_code=201)
def add_screen(screen_dto: ScreenDto, service: ScreenService = Depends(get_screen_service)):
    return service.add_screen(screen_dto)


@router.post("/show", response_model=Show, status_code=201)
def add_show(show_dto: ShowDto, service: ShowService = Depends(get_show_service)):
    return service.add_show(show_dto)
