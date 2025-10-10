from pymongo.database import Database
from typing import List, Optional
from datetime import datetime

from app.models.movie import Movie, MovieElastic


class MovieRepository:
    def __init__(self, db: Database):
        self.collection = db["movie"]
        self.elastic_collection = db.get_collection("movie", codec_options=None)

    def save(self, movie: Movie) -> Movie:
        movie_dict = movie.model_dump(by_alias=True, exclude_none=True)
        if "_id" not in movie_dict and "id" in movie_dict:
            movie_dict["_id"] = movie_dict.pop("id")
        self.collection.save(movie_dict)
        return movie

    def find_by_id(self, movie_id: str) -> Optional[Movie]:
        doc = self.collection.find_one({"_id": movie_id})
        if doc:
            doc["id"] = doc.pop("_id")
            return Movie(**doc)
        return None

    def find_after_last_updated_time(self, last_updated_time: str) -> List[Movie]:
        docs = self.collection.find({"lastUpdated": {"$gte": last_updated_time}})
        movies = []
        for doc in docs:
            doc["id"] = doc.pop("_id")
            movies.append(Movie(**doc))
        return movies

    def find_all(self) -> List[Movie]:
        docs = self.collection.find()
        movies = []
        for doc in docs:
            doc["id"] = doc.pop("_id")
            movies.append(Movie(**doc))
        return movies


class MovieElasticRepository:
    def __init__(self, db: Database = None):
        self.collection = None
        if db is not None:
            try:
                self.collection = db["movie"]
            except Exception:
                pass

    def find_by_id(self, movie_id: str) -> Optional[MovieElastic]:
        if self.collection is None:
            return None
        doc = self.collection.find_one({"_id": movie_id})
        if doc:
            doc["id"] = doc.pop("_id")
            return MovieElastic(**doc)
        return None

    def find_all(self) -> List[MovieElastic]:
        if self.collection is None:
            return []
        docs = self.collection.find()
        movies = []
        for doc in docs:
            doc["id"] = doc.pop("_id")
            movies.append(MovieElastic(**doc))
        return movies

    def save(self, movie: MovieElastic) -> MovieElastic:
        if self.collection is None:
            return movie
        movie_dict = movie.model_dump(by_alias=True, exclude_none=True)
        if "_id" not in movie_dict and "id" in movie_dict:
            movie_dict["_id"] = movie_dict.pop("id")
        self.collection.save(movie_dict)
        return movie

    def save_all(self, movies: List[MovieElastic]) -> List[MovieElastic]:
        if self.collection is None:
            return movies
        for movie in movies:
            self.save(movie)
        return movies

    def delete_all(self):
        if self.collection is not None:
            self.collection.delete_many({})
