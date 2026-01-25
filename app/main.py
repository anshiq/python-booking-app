from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.controllers import admin_router, user_router, config_router
from app.exceptions.handlers import PostExceptions, ErrorResults, ErrorResponse
from app.payment.payment_provider import PaymentProvider
from app.payment.payment_factory import PaymentProviderFactory
from app.payment.paytm_provider import PaytmPaymentProvider
from app.payment.phonepe_provider import PhonePePaymentProvider
from app.config.database import DatabaseManager
from app.config.settings import settings


PaymentProviderFactory.register(PaymentProvider.PAYTM, PaytmPaymentProvider())
PaymentProviderFactory.register(PaymentProvider.PHONEPE, PhonePePaymentProvider())


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await DatabaseManager.close()


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan
)


@app.exception_handler(PostExceptions)
async def post_exception_handler(request: Request, exc: PostExceptions):
    return JSONResponse(
        status_code=exc.error_results.status,
        content={"code": exc.error_results.code, "message": exc.error_results.message}
    )


app.include_router(admin_router)
app.include_router(user_router)
app.include_router(config_router)


@app.get("/")
async def root():
    return {"message": "BookMyShow API", "version": settings.app_version}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
