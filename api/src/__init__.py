from fastapi import FastAPI
from contextlib import asynccontextmanager

from src.auth.routes import auth_router
from src.config import config

version = config.VERSION

@asynccontextmanager
async def life_span(app:FastAPI):

    print("Server started")

    yield

    print("server stopped")

app = FastAPI(title="Neuron",description="A notetaking application that helps ypu remember better",version=version,lifespan=life_span)

app.include_router(auth_router,prefix="/api/{version}/auth",tags=['auth'])