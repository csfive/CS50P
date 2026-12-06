class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity < 0:
            raise ValueError("Invalid capacity")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self._size

    def deposit(self, n):
        if (
            not isinstance(n, int)
            or isinstance(n, bool)
            or n < 0
            or self._size + n > self._capacity
        ):
            raise ValueError("Invalid deposit")
        self._size += n

    def withdraw(self, n):
        if not isinstance(n, int) or isinstance(n, bool) or n < 0 or self._size - n < 0:
            raise ValueError("Invalid withdrawal")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
