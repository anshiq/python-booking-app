from pydantic import BaseModel, Field


class User(BaseModel):
    id: str = Field(default=None)
    name: str
    age: int
    phone_number: str
    email: str
    password: str

    class Config:
        populate_by_name = True
