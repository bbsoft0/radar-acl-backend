from application.services.ingest_radar_data import RadarIngestionService
from infrastructure.radar.mock_radar_adapter import MockRadarAdapter
from infrastructure.cache.in_memory_cache import InMemoryCache
from infrastructure.event_bus.stdout_adapter import StdoutEventBus


def test_ingest_once():
    service = RadarIngestionService(
        radar=MockRadarAdapter(),
        cache=InMemoryCache(),
        event_bus=StdoutEventBus(),
    )
    service.ingest_once()

