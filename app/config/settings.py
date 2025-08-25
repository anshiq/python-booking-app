from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "BookMyShow"
    app_version: str = "1.0.0"

    # MongoDB settings
    mongodb_test_uri: str = "mongodb://localhost:27017/test"
    mongodb_test2_uri: str = "mongodb://localhost:27017/test2"
    mongodb_db1_name: str = "test"
    mongodb_db2_name: str = "test2"

    # Elasticsearch settings
    elasticsearch_nodes: str = "localhost:9200"
    elasticsearch_index: str = "movie"

    # Redis settings
    redis_host: str = "localhost"
    redis_port: int = 6379

    # Config server
    config_server_url: str = "http://localhost:8888"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
