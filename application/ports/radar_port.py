from typing import Protocol, Any


class RadarPort(Protocol):
    def read(self) -> Any:
        ...

