class InMemoryCache:
    def __init__(self):
        self._store = {}

    def store(self, key: str, value):
        self._store[key] = value

