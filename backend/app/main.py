from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.routes.health import router as health_router
from app.core.database import init_db
from app.routes import history
from app.routes import url_check
from app.routes import message_check
from app.core.logger import logger

app = FastAPI(title="SENTRIX API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unexpected error on {request.url}: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "status": "error",
            "message": "Internal server error. Please try again later."
        }
    )


app.include_router(health_router)
app.include_router(url_check.router)
app.include_router(message_check.router)
init_db()
app.include_router(history.router)

@app.get("/")
def root():
    logger.info("Root endpoint was called")
    return {
        "message": "Welcome to SENTRIX Backend API"
    }


@app.get("/test-error")
def test_error():
    result = 10 / 0
    return {"result": result}