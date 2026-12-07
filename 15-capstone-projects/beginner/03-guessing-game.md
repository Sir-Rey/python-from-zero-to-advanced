# Project 3: Number guessing game

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/03-guessing-game.ipynb)

## Problem statement

The computer picks a secret number from 1 to 100. The player guesses, and the computer says "Too low" or "Too high" until the player finds it or runs out of guesses.

## Learning objectives

- Keep track of a program's state in a loop.
- Test a program that uses random numbers.

## Required concepts

`while`, `break` and conditions (Stage 02), functions and `random` (Stage 04).

## Requirements

1. `check_guess(guess, secret)` returns `"low"`, `"high"` or `"correct"`.
2. The player has 7 guesses.
3. Guesses outside 1 to 100 get a message and **don't** use up a turn.
4. At the end, show the number of guesses used, or the secret number if the player lost.

You may assume the player types a whole number. Stage 06 covers other typing mistakes.

## Step-by-step guidance

1. Write and test `check_guess`. It needs no random numbers, which makes it easy to test.
2. Write the loop with a fixed secret, such as 42, so you can check each situation.
3. Add the guess counter. Where must the range check go, so that a bad guess isn't counted?
4. Finally, use `random.randint(1, 100)`.

## Expected output

With a secret of 42:

```text
Guess a number from 1 to 100: 50
Too high
Guess a number from 1 to 100: 500
Please stay between 1 and 100
Guess a number from 1 to 100: 25
Too low
Guess a number from 1 to 100: 42
Correct! You needed 3 guesses.
```

## Your program

```python exercise
import random


def check_guess(guess, secret):
    """Return "low", "high" or "correct"."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
assert check_guess(10, 42) == "low"
assert check_guess(90, 42) == "high"
assert check_guess(42, 42) == "correct"
print("All tests passed")
```

Then play with a fixed secret, and check these by hand:

- [ ] Winning on the first guess
- [ ] Winning on the seventh guess
- [ ] Losing after seven guesses
- [ ] A guess of 0 or 101 doesn't use a turn

## Extension challenges

- Let the player choose an easy, medium or hard range.
- Keep the best score over several rounds.
- Swap roles: you think of a number, and the computer guesses by always trying the middle. Why does it never need more than 7 guesses? Stage 09 explains this method, called binary search.

[← Previous project](02-temperature-converter.md) | [All projects](../README.md) | [Next project →](04-grade-calculator.md)
