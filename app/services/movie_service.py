from typing import List, Optional
from datetime import datetime

from app.models.movie import Movie, MovieElastic
from app.repositories.movie_repository import MovieRepository, MovieElasticRepository
from app.schemas.movie_dto import MovieDto
from app.utils.helpers import make_movie_elastic, make_movie, movie_to_movie_elastic
from app.exceptions.handlers import PostExceptions, ErrorResults
from app.config.database import get_db1_database, DatabaseManager
from app.config.settings import settings
import redis.asyncio as redis


class MovieService:
    def __init__(self):
        db = get_db1_database()
        self.movie_repository = MovieRepository(db)
        self.movie_elastic_repository = MovieElasticRepository(db)
        self._redis_client = None

    async def get_redis(self):
        if self._redis_client is None:
            self._redis_client = await DatabaseManager.get_redis()
        return self._redis_client

    def add_movie(self, movie_dto: MovieDto) -> Movie:
        movie_elastic = make_movie_elastic(movie_dto)
        movie = make_movie(movie_elastic)
        return self.movie_repository.save(movie)

    def all_movies(self) -> List[MovieElastic]:
        movie_els = self.movie_elastic_repository.find_all()
        if not movie_els:
            raise PostExceptions(ErrorResults.MOVIE_NOT_FOUND)
        return movie_els

    def if_movie_present(self, movie_id: str) -> Optional[MovieElastic]:
        return self.movie_elastic_repository.find_by_id(movie_id)

    async def ingest_movies_from_database(self):
        redis_client = await self.get_redis()
        if redis_client is None:
            print("Elasticsearch not available, skipping ingestion")
            return

        self.movie_elastic_repository.delete_all()

        try:
            last_updated_time = await redis_client.get("lastUpdatedTime")
        except Exception:
            last_updated_time = None

        if last_updated_time is None:
            last_updated_time = "1970-01-01T00:00:00"

        curr_time = datetime.now().isoformat()
        print(f"running ingestion {curr_time}")

        movies = self.movie_repository.find_after_last_updated_time(last_updated_time)
        movie_els = [movie_to_movie_elastic(m) for m in movies]
        self.movie_elastic_repository.save_all(movie_els)

        try:
            await redis_client.set("lastUpdatedTime", curr_time)
        except Exception:
            pass
