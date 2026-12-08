# Stage 07 assessment

Work in a VS Code file or a [new Colab notebook](https://colab.research.google.com/#create=true).

## Review questions

1. What is the difference between a class and an object?
2. What does `self` refer to?
3. Why should a list be created in `__init__` and not as a class variable?
4. What does `super().__init__()` do?
5. When is composition better than inheritance?
6. What does `@dataclass` save you from writing?

## Debugging

This should print `North: 22.5`. It has three mistakes.

```python exercise
class Sensor:
    def __init__(self, location):
        location = location
        self.readings = []

    def record(value):
        self.readings.append(value)

    def mean(self):
        return sum(self.readings) / len(self.readings)


sensor = Sensor("North")
sensor.record(21)
sensor.record(24)
print(f"{sensor.location}: {sensor.mean}")
```

## Mini-project: a seed bank

**Problem.** A seed bank needs to track its stock and refuse impossible withdrawals.

**Requirements**

1. A dataclass `SeedLot` with `variety` (text), `grams` (number) and `germination` (a percentage, 90 by default). It raises a `ValueError` for negative grams or a germination outside 0 to 100.
2. A custom exception `SeedBankError`.
3. A class `SeedBank` with:
   - `add(lot)`, which raises a `SeedBankError` if that variety is already there
   - `withdraw(variety, grams)`, which returns the grams left, and raises a `SeedBankError` for an unknown variety or too little seed
   - `low_stock(limit)`, which returns a sorted list of the varieties with less than `limit` grams
   - support for `len(bank)` and `"A" in bank`

**Test it**

```python exercise
bank = SeedBank()
bank.add(SeedLot("A", 500))
bank.add(SeedLot("B", 80, germination=75))
assert len(bank) == 2
assert "A" in bank
assert "Z" not in bank
assert bank.withdraw("A", 450) == 50
assert bank.low_stock(100) == ["A", "B"]
for action in [
    lambda: bank.withdraw("A", 999),
    lambda: bank.withdraw("Z", 1),
    lambda: bank.add(SeedLot("A", 10)),
]:
    try:
        action()
        print("Should have failed")
    except SeedBankError:
        pass
try:
    SeedLot("C", -5)
    print("Should have failed")
except ValueError:
    print("All tests passed")
```

**Extension.** Add `save(path)` and a class method `load(path)`, using JSON.

**Ready to move on?** If your seed bank passes its tests, start the [intermediate projects](../15-capstone-projects/README.md). See the [solutions](../solutions/07-object-oriented-programming.md) when you have tried it.
