from app.controllers.admin_controller import router as admin_router
from app.controllers.user_controller import router as user_router
from app.controllers.config_controller import router as config_router

__all__ = ["admin_router", "user_router", "config_router"]
