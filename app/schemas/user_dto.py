from pydantic import BaseModel


class UserDto(BaseModel):
    name: str
    age: int
    phone_number: str
    email: str
    password: str
