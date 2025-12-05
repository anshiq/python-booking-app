from fastapi import APIRouter, Depends
from typing import List

from app.models.config import Config
from app.services.config_service import ConfigService

router = APIRouter(prefix="/config", tags=["config"])


def get_config_service():
    return ConfigService()


@router.get("/db-type", response_model=List[Config], status_code=200)
def get_by_db_type(db_type: str, service: ConfigService = Depends(get_config_service)):
    return service.get_by_db_type(db_type)


@router.get("/get-by-type-and-hashId", response_model=Config, status_code=200)
def get_by_type_and_hash_id(
    db_type: str,
    hash_id: str,
    service: ConfigService = Depends(get_config_service)
):
    return service.get_by_db_type_and_hash_id(db_type, hash_id)
