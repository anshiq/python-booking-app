from pydantic import BaseModel


class ScreenDto(BaseModel):
    name: str
    theatre_id: str
