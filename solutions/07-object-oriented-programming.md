# Solutions: Stage 07

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: Why objects?

<details><summary>Show answers</summary>

1. A class.
2. The object `sensor`.
3. One class, two objects:

```python
class Cat:
    def speak(self):
        print("Meow")


Cat().speak()
Cat().speak()
```

Output:

```text
Meow
Meow
```

4. Add one for each vowel:

```python
class Counter:
    def start(self):
        self.count = 0

    def add(self):
        self.count += 1


vowels = Counter()
vowels.start()
for letter in "agriculture":
    if letter in "aeiou":
        vowels.add()
print(vowels.count)
```

Output:

```text
5
```

5. Each light has its own `is_on`:

```python
class Light:
    def switch_on(self):
        self.is_on = True

    def switch_off(self):
        self.is_on = False

    def report(self):
        if self.is_on:
            print("on")
        else:
            print("off")


porch = Light()
kitchen = Light()
porch.switch_on()
kitchen.switch_off()
porch.report()
kitchen.report()
```

Output:

```text
on
off
```

Calling `report` before either switch gives an `AttributeError`, because `is_on` doesn't exist yet. `__init__` solves that in the next lesson.

</details>

## Lesson 2: \_\_init\_\_ and methods

<details><summary>Show answers</summary>

1. Automatically, each time an object is created.
2. `self.` stores the value on the object. Without it, the value is local and is lost.
3. Both methods use the stored values:

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


shape = Rectangle(5, 3)
print(shape.area(), shape.perimeter())
```

Output:

```text
15 16
```

4. The empty list is created for each student:

```python
class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def average(self):
        if not self.scores:
            return None
        return sum(self.scores) / len(self.scores)


ama = Student("Ama")
ama.add_score(70)
ama.add_score(80)
print(ama.name, ama.average())
```

Output:

```text
Ama 75.0
```

5. Work out how much can really move, then move that much:

```python
class WaterTank:
    def __init__(self, capacity):
        self.capacity = capacity
        self.level = 0

    def fill(self, litres):
        """Add water and return the overflow."""
        added = min(litres, self.capacity - self.level)
        self.level += added
        return litres - added

    def drain(self, litres):
        """Remove water and return the amount that came out."""
        removed = min(litres, self.level)
        self.level -= removed
        return removed


tank = WaterTank(100)
print(tank.fill(130), tank.level)
print(tank.drain(30), tank.level)
print(tank.drain(500), tank.level)
```

Output:

```text
30 100
30 70
70 0
```

</details>

## Lesson 3: Class variables

<details><summary>Show answers</summary>

1. A class variable goes in the class, outside the methods. An instance variable is set with `self.`, usually in `__init__`.
2. `5 1`. Only `a` has its own `size`.
3 and 4. The class method works out the radius, then uses the normal constructor:

```python
class Circle:
    PI = 3.14159

    def __init__(self, radius):
        self.radius = radius

    @classmethod
    def from_diameter(cls, diameter):
        return cls(diameter / 2)

    def area(self):
        return self.PI * self.radius**2


print(f"{Circle(2).area():.2f}")
print(f"{Circle.from_diameter(4).area():.2f}")
```

Output:

```text
12.57
12.57
```

5. The counter belongs to the class:

```python
class Specimen:
    _last_number = 0

    def __init__(self):
        Specimen._last_number += 1
        self.code = f"SP-{Specimen._last_number:03d}"

    @classmethod
    def reset(cls):
        cls._last_number = 0


print(Specimen().code, Specimen().code)
Specimen.reset()
print(Specimen().code)
```

Output:

```text
SP-001 SP-002
SP-001
```

</details>

## Lesson 4: Special methods

<details><summary>Show answers</summary>

1. `__len__`.
2. `__str__` is for people and is used by `print`. `__repr__` is for programmers and appears in lists and while debugging.
3. Three small methods:

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def __str__(self):
        return f"{self.celsius:.1f} C"

    def __lt__(self, other):
        return self.celsius < other.celsius

    def __eq__(self, other):
        return self.celsius == other.celsius


print(Temperature(25))
print(Temperature(20) < Temperature(25), Temperature(5) == Temperature(5))
```

Output:

```text
25.0 C
True True
```

4. Each method passes the question on to the list:

```python
class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)

    def __contains__(self, song):
        return song in self.songs

    def __str__(self):
        return ", ".join(self.songs)


playlist = Playlist(["Song A", "Song B"])
print(len(playlist), "Song A" in playlist)
print(playlist)
```

Output:

```text
2 True
Song A, Song B
```

5. Check before adding:

```python
class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError(f"cannot add {self.currency} and {other.currency}")
        return Money(self.amount + other.amount, self.currency)

    def __repr__(self):
        return f"Money({self.amount}, {self.currency!r})"


print(Money(5, "GHS") + Money(7, "GHS"))
try:
    Money(5, "GHS") + Money(7, "USD")
except ValueError as error:
    print(error)
```

Output:

```text
Money(12, 'GHS')
cannot add GHS and USD
```

</details>

## Lesson 5: Encapsulation

<details><summary>Show answers</summary>

1. It's internal. Code outside the class shouldn't use it.
2. `x.area`, without brackets.
3 and 4. `kind` is worked out from `ph`, so the two always agree:

```python
class Soil:
    def __init__(self, ph):
        self.ph = ph

    @property
    def ph(self):
        return self._ph

    @ph.setter
    def ph(self, value):
        if not 0 <= value <= 14:
            raise ValueError(f"pH must be from 0 to 14, got {value}")
        self._ph = value

    @property
    def kind(self):
        if self.ph < 7:
            return "acidic"
        if self.ph > 7:
            return "alkaline"
        return "neutral"


soil = Soil(5.5)
print(soil.kind)
soil.ph = 8
print(soil.kind)
```

Output:

```text
acidic
alkaline
```

5. One checking method is used everywhere:

```python
class Germination:
    def __init__(self, planted, germinated):
        self._set(planted, germinated)

    def _set(self, planted, germinated):
        if planted <= 0 or not 0 <= germinated <= planted:
            raise ValueError(f"impossible: {germinated} of {planted}")
        self._planted = planted
        self._germinated = germinated

    @property
    def planted(self):
        return self._planted

    @planted.setter
    def planted(self, value):
        self._set(value, self._germinated)

    @property
    def germinated(self):
        return self._germinated

    @germinated.setter
    def germinated(self, value):
        self._set(self._planted, value)

    @property
    def percent(self):
        return self._germinated / self._planted * 100


tray = Germination(50, 46)
print(tray.percent)
try:
    tray.planted = 40
except ValueError as error:
    print(error)
print(tray.planted)
```

Output:

```text
92.0
impossible: 46 of 40
50
```

The check happens before anything is stored, so a refused change leaves the object as it was.

</details>

## Lesson 6: Inheritance

<details><summary>Show answers</summary>

1. `A`.
2. The parent class.
3. The children inherit `__init__`:

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Cow(Animal):
    def speak(self):
        return "Moo"


class Hen(Animal):
    def speak(self):
        return "Cluck"


for animal in [Cow("Daisy"), Hen("Pearl"), Animal("Mystery")]:
    print(animal.name, animal.speak())
```

Output:

```text
Daisy Moo
Pearl Cluck
Mystery ...
```

4. The class needs only a docstring:

```python error
class NegativeHeightError(Exception):
    """A plant height is below zero."""


def check_height(height_cm):
    if height_cm < 0:
        raise NegativeHeightError(f"got {height_cm} cm")
    return height_cm


print(check_height(150))
check_height(-3)
```

Output:

```text
150
NegativeHeightError: got -3 cm
```

5. `add_interest` reuses `deposit`:

```python
class InsufficientFundsError(Exception):
    """There isn't enough money in the account."""


class Account:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(f"balance is {self.balance}")
        self.balance -= amount


class SavingsAccount(Account):
    def __init__(self, balance, rate):
        super().__init__(balance)
        self.rate = rate

    def add_interest(self):
        self.deposit(self.balance * self.rate)


savings = SavingsAccount(200, rate=0.05)
savings.add_interest()
print(savings.balance)
try:
    savings.withdraw(1000)
except InsufficientFundsError as error:
    print("Refused:", error)
```

Output:

```text
210.0
Refused: balance is 210.0
```

</details>

## Lesson 7: Polymorphism

<details><summary>Show answers</summary>

1. `len()` and `+` both work on several types. `print()` and `sorted()` are others.
2. Python raises a `TypeError`.
3 and 4. The abstract class makes `water_needed` compulsory:

```python
from abc import ABC, abstractmethod


class Crop(ABC):
    @abstractmethod
    def water_needed(self, area_m2):
        """Return the litres needed."""


class Maize(Crop):
    def water_needed(self, area_m2):
        return 5 * area_m2


class Rice(Crop):
    def water_needed(self, area_m2):
        return 10 * area_m2


for crop in [Maize(), Rice()]:
    print(type(crop).__name__, crop.water_needed(20))
```

Output:

```text
Maize 100
Rice 200
```

5. A value is kept only if every filter agrees:

```python
from abc import ABC, abstractmethod


class Filter(ABC):
    @abstractmethod
    def keep(self, value):
        """Return True to keep the value."""


class AboveFilter(Filter):
    def __init__(self, limit):
        self.limit = limit

    def keep(self, value):
        return value > self.limit


class NotMissingFilter(Filter):
    def keep(self, value):
        return value is not None


def apply_filters(values, filters):
    """Return the values that pass every filter."""
    return [value for value in values if all(f.keep(value) for f in filters)]


print(apply_filters([5, None, 12, 8], [NotMissingFilter(), AboveFilter(6)]))
```

Output:

```text
[12, 8]
```

The order matters. `all` stops at the first False, so `None` never reaches `AboveFilter`, which couldn't compare it.

</details>

## Lesson 8: Composition and dataclasses

<details><summary>Show answers</summary>

1. (a) A greenhouse has a sensor. (b) Sorghum is a cereal. (c) A trial has plots.
2. `__init__` and `__repr__`. It also writes `__eq__`.
3 and 4. `Survey` has birds:

```python
from dataclasses import dataclass


@dataclass
class Bird:
    species: str
    count: int = 1


class Survey:
    def __init__(self, birds):
        self.birds = birds

    def total(self):
        return sum(bird.count for bird in self.birds)


birds = [Bird("weaver", 12), Bird("dove")]
print(birds)
print(Survey(birds).total())
```

Output:

```text
[Bird(species='weaver', count=12), Bird(species='dove', count=1)]
13
```

5. `x` and `y` are the top-left corner, as in most image tools:

```python
from dataclasses import dataclass, field


@dataclass
class Box:
    x: int
    y: int
    width: int
    height: int
    label: str

    def area(self):
        return self.width * self.height

    def contains(self, px, py):
        return self.x <= px < self.x + self.width and self.y <= py < self.y + self.height


@dataclass
class ImageLabels:
    file_name: str
    boxes: list = field(default_factory=list)

    def counts(self):
        result = {}
        for box in self.boxes:
            result[box.label] = result.get(box.label, 0) + 1
        return result


image = ImageLabels("panicle_001.jpg")
image.boxes.append(Box(10, 20, 100, 50, "damaged"))
image.boxes.append(Box(200, 40, 80, 60, "healthy"))
image.boxes.append(Box(300, 90, 40, 40, "damaged"))
print(image.counts())
print(image.boxes[0].area(), image.boxes[0].contains(15, 25), image.boxes[0].contains(0, 0))
```

Output:

```text
{'damaged': 2, 'healthy': 1}
5000 True False
```

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. A class is the blueprint. An object is one thing built from it.
2. The object the method was called on.
3. A class variable is shared, so all objects would use the same list.
4. It runs the parent's setup.
5. When the relationship is "has a", or when you want to swap parts.
6. `__init__`, `__repr__` and `__eq__`.

**Debugging.** `location` isn't stored with `self.`, `record` has no `self` parameter, and `mean` isn't called:

```python
class Sensor:
    def __init__(self, location):
        self.location = location
        self.readings = []

    def record(self, value):
        self.readings.append(value)

    def mean(self):
        return sum(self.readings) / len(self.readings)


sensor = Sensor("North")
sensor.record(21)
sensor.record(24)
print(f"{sensor.location}: {sensor.mean()}")
```

Output:

```text
North: 22.5
```

**Mini-project**

```python
from dataclasses import dataclass


class SeedBankError(Exception):
    """An action the seed bank can't carry out."""


@dataclass
class SeedLot:
    """An amount of seed of one variety."""

    variety: str
    grams: float
    germination: float = 90

    def __post_init__(self):
        if self.grams < 0:
            raise ValueError(f"grams cannot be negative, got {self.grams}")
        if not 0 <= self.germination <= 100:
            raise ValueError(f"germination must be 0 to 100, got {self.germination}")


class SeedBank:
    """A collection of seed lots, one for each variety."""

    def __init__(self):
        self._lots = {}

    def __len__(self):
        return len(self._lots)

    def __contains__(self, variety):
        return variety in self._lots

    def add(self, lot):
        if lot.variety in self:
            raise SeedBankError(f"{lot.variety} is already in the bank")
        self._lots[lot.variety] = lot

    def withdraw(self, variety, grams):
        """Take out seed and return the grams left."""
        if variety not in self:
            raise SeedBankError(f"no variety called {variety}")
        lot = self._lots[variety]
        if grams > lot.grams:
            raise SeedBankError(f"only {lot.grams} g of {variety} left")
        lot.grams -= grams
        return lot.grams

    def low_stock(self, limit):
        return sorted(lot.variety for lot in self._lots.values() if lot.grams < limit)


bank = SeedBank()
bank.add(SeedLot("A", 500))
bank.add(SeedLot("B", 80, germination=75))
assert len(bank) == 2
assert "A" in bank
assert bank.withdraw("A", 450) == 50
assert bank.low_stock(100) == ["A", "B"]
try:
    bank.withdraw("A", 999)
except SeedBankError as error:
    print("Refused:", error)
print("All tests passed")
```

Output:

```text
Refused: only 50 g of A left
All tests passed
```

`SeedBank` **has** seed lots, so this is composition. Inside the class, `variety in self` uses our own `__contains__`.

</details>
