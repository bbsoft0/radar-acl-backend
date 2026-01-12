from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class Timestamp:
    value: datetime

    @staticmethod
    def now() -> "Timestamp":
        return Timestamp(datetime.now(timezone.utc))

