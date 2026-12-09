from threading import Lock


class OrderNumbers:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._number = 0
            return cls._instance

    def next_number(self) -> int:
        with self._lock:
            self._number += 1
            return self._number
