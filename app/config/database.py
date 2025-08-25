from pymongo import MongoClient
from motor.motor_asyncio import AsyncIOMotorClient
from elasticsearch import AsyncElasticsearch
import redis.asyncio as redis
from typing import Optional

from app.config.settings import settings


class DatabaseManager:
    _mongo_client: Optional[MongoClient] = None
    _async_mongo_client: Optional[AsyncIOMotorClient] = None
    _redis_client: Optional[redis.Redis] = None
    _es_client: Optional[AsyncElasticsearch] = None

    @classmethod
    def get_mongo_client(cls) -> MongoClient:
        if cls._mongo_client is None:
            cls._mongo_client = MongoClient(settings.mongodb_test_uri)
        return cls._mongo_client

    @classmethod
    def get_async_mongo_client(cls) -> AsyncIOMotorClient:
        if cls._async_mongo_client is None:
            cls._async_mongo_client = AsyncIOMotorClient(settings.mongodb_test_uri)
        return cls._async_mongo_client

    @classmethod
    def get_database(cls, db_name: str = None):
        client = cls.get_mongo_client()
        if db_name == settings.mongodb_db2_name:
            return client[settings.mongodb_db2_name]
        return client[settings.mongodb_db1_name]

    @classmethod
    def get_db1_database(cls):
        return cls.get_mongo_client()[settings.mongodb_db1_name]

    @classmethod
    def get_db2_database(cls):
        return cls.get_mongo_client()[settings.mongodb_db2_name]

    @classmethod
    async def get_redis(cls) -> redis.Redis:
        if cls._redis_client is None:
            cls._redis_client = redis.Redis(
                host=settings.redis_host,
                port=settings.redis_port,
                decode_responses=True
            )
        return cls._redis_client

    @classmethod
    def get_elasticsearch(cls) -> Optional[AsyncElasticsearch]:
        if cls._es_client is None:
            try:
                cls._es_client = AsyncElasticsearch(
                    hosts=[settings.elasticsearch_nodes],
                    verify_certs=False
                )
            except Exception:
                return None
        return cls._es_client

    @classmethod
    async def close(cls):
        if cls._mongo_client:
            cls._mongo_client.close()
        if cls._async_mongo_client:
            cls._async_mongo_client.close()
        if cls._redis_client:
            await cls._redis_client.close()
        if cls._es_client:
            await cls._es_client.close()


def get_database(db_name: str = None):
    return DatabaseManager.get_database(db_name)


def get_db1_database():
    return DatabaseManager.get_db1_database()


def get_db2_database():
    return DatabaseManager.get_db2_database()


async def get_elasticsearch():
    return DatabaseManager.get_elasticsearch()


async def get_redis():
    return await DatabaseManager.get_redis()
