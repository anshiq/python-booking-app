from pydantic import BaseModel, Field


class Config(BaseModel):
    id: str = Field(default=None)
    hash_id: str
    db_name: str
    db_type: str
    user_name: str
    password: str
    host: str

    class Config:
        populate_by_name = True
