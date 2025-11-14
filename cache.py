import time

class SimpleCache:
    def __init__(self, ttl=10):
        self.data = {}
        self.ttl = ttl

    def get(self, key):
        entry = self.data.get(key)
        if not entry:
            return None

        value, timestamp = entry
        if time.time() - timestamp > self.ttl:
            self.data.pop(key, None)
            return None
        return value

    def set(self, key, value):
        self.data[key] = (value, time.time())
