from domain.entities.radar_frame import RadarFrame
from domain.value_objects.timestamp import Timestamp


def sanitize(raw: dict) -> RadarFrame:
    # Minimal validation placeholder
    return RadarFrame(
        timestamp=Timestamp.now(),
        payload=raw,
    )
