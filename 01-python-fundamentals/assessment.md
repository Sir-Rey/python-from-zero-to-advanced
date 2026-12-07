# Stage 01 assessment

## Review questions

1. Why is `=` not the same as "equals"?
2. What type does `10 / 5` give?
3. If `code = "ABCDE"`, what is `code[1:4]`?
4. Why must you convert the result of `input()` before doing arithmetic?
5. Why is `==` risky with decimal numbers?
6. What is wrong with `if`-style questions such as `colour == "red" or "blue"`?

## Debugging

This program should print the total cost of 3 bags at 12.50 each. It has three mistakes.

```python exercise
bags = input("Bags: ")
price = 12.50
total = bag * price
print("Total: {total:.2f}")
```

## Mini-project: field plot calculator

**Problem.** A technician needs a quick way to turn plot measurements into a yield.

**Requirements**

1. Ask for the variety name, plot length (m), plot width (m) and grain weight (kg).
2. Tidy the variety name: no extra spaces, and a capital first letter.
3. Calculate the area, and the yield in tonnes per hectare.
4. Show whether the yield is within the expected range of 1 to 10 t/ha.

**Expected output** for the inputs `  sorghum `, `5`, `3` and `6.3`:

```text
Variety: Sorghum
Area: 15.0 m2
Yield: 4.20 t/ha
Within expected range: True
```

**Test it**

| Length | Width | Grain | Expected yield | In range? |
|---|---|---|---|---|
| 5 | 3 | 6.3 | 4.20 | True |
| 10 | 10 | 5 | 0.50 | False |
| 2 | 2 | 8 | 20.00 | False |

**Extension.** Also show how many 50 kg bags one hectare would fill, as a whole number.

**Ready to move on?** Continue to [Stage 02](../02-control-flow/README.md) once your calculator passes all three tests. See the [solutions](../solutions/01-python-fundamentals.md) when you have tried it.
