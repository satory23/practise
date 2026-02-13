class EvenNumbers:
    def __init__(self, n):
        try:
            self.n = int(n)
        except (TypeError, ValueError):
            self.n = 0
        self.current = 0

    def __iter__(self):
        self.current = 0
        return self

    def __next__(self):
        if self.current >= self.n:
            raise StopIteration
        value = self.current * 2
        self.current += 1
        return value