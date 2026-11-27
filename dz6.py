class Countdown:
    """Ітерований об'єкт: при ітерації повертає генератор."""

    def __init__(self, start):
        self.start = start

    def __iter__(self):
        n = self.start
        while n > 0:
            yield n
            n -= 1


countdown = Countdown(5)

for x in countdown:
    print(x)

print(list(countdown))

import types
print(isinstance(iter(countdown), types.GeneratorType))