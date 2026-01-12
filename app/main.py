from fastapi import FastAPI

from app.lifespan import lifespan
from application.services.ingest_radar_data import RadarIngestionService
from infrastructure.radar.mock_radar_adapter import MockRadarAdapter
from infrastructure.cache.in_memory_cache import InMemoryCache
from infrastructure.event_bus.stdout_adapter import StdoutEventBus

app = FastAPI(title="Radar ACL Backend", lifespan=lifespan)


@app.post("/ingest")
def ingest():
    service = RadarIngestionService(
        radar=MockRadarAdapter(),
        cache=InMemoryCache(),
        event_bus=StdoutEventBus(),
    )
    service.ingest_once()
    return {"status": "ok"}

