from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app):
    print("Starting system...")
    yield
    print("Shutting down system...")

