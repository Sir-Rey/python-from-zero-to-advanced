# Lesson 8: SymPy

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/08-sympy.ipynb)

## Learning objectives

- Do algebra with symbols.
- Solve equations and find derivatives.

## At a glance

| | |
|---|---|
| **What it is** | A library for exact mathematics |
| **Why it exists** | Normal Python only calculates with numbers. SymPy works with x and y |
| **Install** | `python -m pip install sympy` |
| **Import** | `import sympy as sp` |
| **Main object** | The symbol |
| **Limits** | Slow for large numerical work. Use NumPy for that |
| **Use it when** | You want to rearrange a formula, solve it, or check your algebra |

## The idea in plain English

A calculator tells you that √8 is 2.828427. A mathematician writes 2√2, which is exact. SymPy is the mathematician.

## Why it matters

It can rearrange a formula from a paper, or check your homework.

## Simple examples

### Exact numbers

```python
import sympy as sp

print(sp.sqrt(8))
print(sp.Rational(1, 3) + sp.Rational(1, 6))
print(sp.sqrt(8).evalf(5))
```

Output:

```text
2*sqrt(2)
1/2
2.8284
```

`evalf(5)` gives a decimal with 5 digits.

### Symbols

```python
import sympy as sp

x, y = sp.symbols("x y")
expression = 2 * x + 3 * x + y
print(expression)
print(expression.subs({x: 2, y: 1}))
```

Output:

```text
5*x + y
11
```

`symbols` creates unknowns. `subs` puts numbers in their place.

### Expand and factor

```python
import sympy as sp

x = sp.symbols("x")
print(sp.expand((x + 2) * (x - 3)))
print(sp.factor(x**2 - x - 6))
print(sp.simplify((x**2 - 1) / (x - 1)))
```

Output:

```text
x**2 - x - 6
(x - 3)*(x + 2)
x + 1
```

### Solve an equation

```python
import sympy as sp

x = sp.symbols("x")
print(sp.solve(sp.Eq(3 * x + 4, 19), x))
print(sp.solve(x**2 - x - 6, x))
```

Output:

```text
[5]
[-2, 3]
```

`Eq(a, b)` means "a equals b". Without it, SymPy assumes "= 0".

## More examples

### Two equations

Two bags of maize and one of rice cost 14. One of each costs 10.5:

```python
import sympy as sp

maize, rice = sp.symbols("maize rice")
answer = sp.solve([sp.Eq(2 * maize + rice, 14), sp.Eq(maize + rice, sp.Rational(21, 2))], [maize, rice])
print(answer[maize], answer[rice])
```

Output:

```text
7/2 7
```

### Rearrange a formula

Dilutions use C1 x V1 = C2 x V2. What is V1?

```python
import sympy as sp

c1, v1, c2, v2 = sp.symbols("c1 v1 c2 v2", positive=True)
formula = sp.solve(sp.Eq(c1 * v1, c2 * v2), v1)[0]
print(formula)
print(formula.subs({c1: 10, c2: 2, v2: 50}))
```

Output:

```text
c2*v2/c1
10
```

To make 50 ml at a concentration of 2 from a stock of 10, take 10 ml.

### Derivatives

A **derivative** is the rate of change:

```python
import sympy as sp

x = sp.symbols("x")
print(sp.diff(x**3 + 2 * x, x))
print(sp.diff(sp.sin(x), x))
```

Output:

```text
3*x**2 + 2
cos(x)
```

### Find the best amount of fertiliser

Suppose yield = 2 + 0.04n - 0.0002n², where n is the nitrogen in kg/ha. The top of the curve is where the rate of change is zero:

```python
import sympy as sp

n = sp.symbols("n")
grain = 2 + sp.Rational(4, 100) * n - sp.Rational(2, 10000) * n**2
best = sp.solve(sp.diff(grain, n), n)[0]
print(best, grain.subs(n, best))
```

Output:

```text
100 4
```

The yield peaks at 100 kg/ha, with 4 t/ha. (The formula is invented.)

### Integrals

```python
import sympy as sp

x = sp.symbols("x")
print(sp.integrate(2 * x, x))
print(sp.integrate(x**2, (x, 0, 3)))
```

Output:

```text
x**2
9
```

The second is the area under x² from 0 to 3.

### Turn a formula into a fast function

```python
import numpy as np
import sympy as sp

n = sp.symbols("n")
formula = 2 + 0.04 * n - 0.0002 * n**2
calculate = sp.lambdify(n, formula, "numpy")
print(calculate(np.array([0, 50, 100])).round(2).tolist())
```

Output:

```text
[2.0, 3.5, 4.0]
```

Work out the formula with SymPy, then calculate with NumPy.

### Write it for a document

```python
import sympy as sp

x = sp.symbols("x")
print(sp.latex(sp.sqrt(x) / 2))
```

Output:

```text
\frac{\sqrt{x}}{2}
```

This is LaTeX, which many journals and thesis templates use. In a notebook, a formula on the last line of a cell is displayed beautifully.

## Common mistakes

- **Writing `1/3` for an exact third.** Python turns it into a decimal first. Use `sp.Rational(1, 3)`.
- **Using `=` or `==` for an equation.** Use `sp.Eq`.
- **Forgetting to create the symbols.**

> **Coming from R?** Base R has `D()` for simple derivatives. The `Ryacas` package does more.

## Practical applications

Dilutions, optimum doses, and checking formulas before you code them.

## Exercises

**Level 1**

1. What does `sp.solve(x - 4, x)` give?
2. Why is `sp.Rational(1, 3)` better than `1/3` here?

**Level 2**

3. Rearrange F = C x 9/5 + 32 to give C.
4. Find the derivative of `5*x**2 + 3*x`, and its value at x = 2.

## Challenge

5. A rectangular plot needs 40 m of fence. Use SymPy to find the length and width that give the largest area.

## Summary

SymPy does exact algebra: solve, rearrange, differentiate and integrate. Use `lambdify` to move to NumPy.

## Further reading

- [SymPy: Introductory tutorial](https://docs.sympy.org/latest/tutorials/intro-tutorial/index.html)

[← Previous](07-statsmodels.md) | [Stage overview](../README.md) | [Next: scikit-learn →](09-scikit-learn.md)
