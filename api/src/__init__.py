from fastapi import FastAPI
from contextlib import asynccontextmanager

version = "v0.1"

@asynccontextmanager
async def life_span(app:FastAPI):

    print("Server started")

    yield

    print("server stopped")

app = FastAPI(title="Neuron",description="A notetaking application that helps ypu remember better",version=version,lifespan=life_span)
