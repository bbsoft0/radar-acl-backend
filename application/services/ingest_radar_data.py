from application.ports.radar_port import RadarPort
from application.ports.cache_port import CachePort
from application.ports.event_bus_port import EventBusPort
from anti_corruption.mapper import sanitize


class RadarIngestionService:
    def __init__(
        self,
        radar: RadarPort,
        cache: CachePort,
        event_bus: EventBusPort,
    ):
        self._radar = radar
        self._cache = cache
        self._event_bus = event_bus

    def ingest_once(self) -> None:
        raw = self._radar.read()
        frame = sanitize(raw)

        self._cache.store("latest_frame", frame)
        self._event_bus.publish(frame)

