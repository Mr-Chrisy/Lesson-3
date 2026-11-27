result = []


def divider(a, b):
    if a < b:
        raise ValueError
    if b > 100:
        raise IndexError
    return a / b

data = [(10, 2), (2, 5), ("123", 4), (18, 0), ([], 15), (8, 4)]

for a, b in data:
    try:
        res = divider(a, b)
    except ValueError:
        print(f"ValueError: {a!r} < {b!r}")
    except IndexError:
        print(f"IndexError: {b!r} > 100")
    except ZeroDivisionError as e:
        print(f"ZeroDivisionError для пари ({a!r}, {b!r}): {e}")
    except TypeError as e:
        print(f"TypeError для пари ({a!r}, {b!r}): {e}")
    else:
        result.append(res)

print(result)

