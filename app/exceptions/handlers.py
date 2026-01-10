from enum import Enum
from typing import Optional


class ErrorResults(Enum):
    USER_ALREADY_EXISTS = ("USER_ALREADY_EXISTS", "User Already Exists", 409)
    MOVIE_NOT_FOUND = ("MOVIE_NOT_FOUND", "Movies Not Found", 404)
    SEAT_NOT_AVAILABLE = ("SEAT_NOT_AVAILABLE", "Seat Not Available", 404)

    def __init__(self, code: str, message: str, status: int):
        self.code = code
        self.message = message
        self.status = status


class PostExceptions(Exception):
    def __init__(self, error_results: ErrorResults):
        self.error_results = error_results
        super().__init__(error_results.message)


class ErrorResponse:
    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message


async def global_exception_handler(request, exc: PostExceptions):
    from fastapi.responses import JSONResponse
    return JSONResponse(
        status_code=exc.error_results.status,
        content={"code": exc.error_results.code, "message": exc.error_results.message}
    )
