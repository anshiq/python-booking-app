from pydantic import BaseModel


class ConfigDto(BaseModel):
    db_name: str
    hash_id: str
    db_type: str
    user_name: str
    password: str
    host: str
