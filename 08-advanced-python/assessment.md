# Stage 08 assessment

Work in a VS Code file or a [new Colab notebook](https://colab.research.google.com/#create=true).

## Review questions

1. When does a shallow copy cause trouble?
2. Why does looping over a `zip` object a second time give nothing?
3. What is the difference between a list comprehension and a generator expression?
4. What does `@timed` do to the function below it?
5. Does Python enforce type hints?
6. Why record dates as `2026-06-14`?

## Debugging

This decorator should double a function's result, so the program should print 10. It has two mistakes.

```python exercise
def doubled(function):
    def wrapper():
        function(*args) * 2

    return wrapper


@doubled
def add(a, b):
    return a + b


print(add(2, 3))
```

## Mini-project: a photo log

**Problem.** A phone has saved field photos with names such as `2026-06-14_0830_plot3_net.jpg`. You want organised information from the names.

**Requirements**

1. An enum `Protection` with `NONE = "none"` and `NET = "net"`.
2. A dataclass `Photo` with `taken` (a `datetime`), `plot` (an `int`) and `protection`.
3. `parse_name(name) -> Photo | None`, using a regular expression. It returns `None` for names that don't fit.
4. A generator `read_photos(names)` that yields only the valid photos.
5. `days_covered(photos) -> int`, the number of days from the first photo to the last.

**Test it**

```python exercise
names = [
    "2026-06-14_0830_plot3_net.jpg",
    "2026-06-20_1715_plot12_none.jpg",
    "holiday.jpg",
    "2026-13-40_0830_plot3_net.jpg",
]
photo = parse_name(names[0])
assert photo.plot == 3
assert photo.protection is Protection.NET
assert photo.taken.hour == 8
assert parse_name("holiday.jpg") is None
assert parse_name(names[3]) is None
photos = list(read_photos(names))
assert len(photos) == 2
assert days_covered(photos) == 6
print("All tests passed")
```

**Extension.** Write `group_by(photos, key)`, which takes any function as the key. Use it to group the photos by plot, and by morning or afternoon.

**Ready to move on?** Continue to [Stage 09](../09-algorithms-and-data-structures/README.md). See the [solutions](../solutions/08-advanced-python.md) when you have tried it.
