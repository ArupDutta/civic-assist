from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.database import Base, engine
from app.exceptions import register_exception_handlers
from app.logging import configure_logging, get_logger
from app.services.config_service import validate_configuration
from app.config import settings

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    Base.metadata.create_all(bind=engine)
    
    logger.info("Starting Civic Assist Backend...")
    validate_configuration()
    logger.info("Application startup completed successfully.")

    yield



app = FastAPI(
    title="Civic Assist Backend",
    description="Backend API for the Civic Assist chatbot.",
    version="1.0.0",
    lifespan=lifespan
)


configure_logging()


# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception handlers
register_exception_handlers(app)


# Routers
app.include_router(router)



@app.get("/")
def root():
    return {"message": "Welcome to Civic Assist Backend!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}