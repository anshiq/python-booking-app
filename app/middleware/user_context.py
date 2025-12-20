import threading
from typing import Optional

_thread_local = threading.local()


class UserContext:
    @staticmethod
    def set_user_thread_id(user_id: str):
        _thread_local.user_id = user_id

    @staticmethod
    def get_user_thread_id() -> Optional[str]:
        return getattr(_thread_local, 'user_id', None)

    @staticmethod
    def create_copy():
        return getattr(_thread_local, 'user_id', None)


async def user_context_dependency(user_id: str = None) -> Optional[str]:
    if user_id:
        UserContext.set_user_thread_id(user_id)
    return UserContext.get_user_thread_id()
