from typing import Protocol, Any


class CachePort(Protocol):
    def store(self, key: str, value: Any) -> None:
        ...

