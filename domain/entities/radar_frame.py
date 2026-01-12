from dataclasses import dataclass
from domain.value_objects.timestamp import Timestamp


@dataclass(frozen=True)
class RadarFrame:
    timestamp: Timestamp
    payload: dict

