# R to Python

A quick comparison for the stages available so far.

| Task | R | Python |
|---|---|---|
| Assign | `x <- 5` | `x = 5` |
| Power | `2^3` | `2 ** 3` |
| Remainder | `7 %% 2` | `7 % 2` |
| Whole-number division | `7 %/% 2` | `7 // 2` |
| True and false | `TRUE`, `FALSE` | `True`, `False` |
| And, or, not | `&&`, `\|\|`, `!` | `and`, `or`, `not` |
| Text length | `nchar(x)` | `len(x)` |
| Join text | `paste0("a", "b")` | `"a" + "b"` |
| Values in text | `sprintf("%.2f", x)` | `f"{x:.2f}"` |
| First three characters | `substr(x, 1, 3)` | `x[0:3]` |
| To number | `as.numeric(x)` | `float(x)` |
| Type of a value | `class(x)` | `type(x)` |
| Loop over 1 to 3 | `for (i in 1:3)` | `for i in range(1, 4):` |
| Skip an item | `next` | `continue` |
| Run a script | `Rscript file.R` | `python file.py` |

## Four differences that catch R users

1. **Python counts from 0.** The first item is `x[0]`.
2. **The end is left out.** `x[0:3]` gives items 0, 1 and 2.
3. **`x[-1]` is the last item**, not "everything except the first".
4. **Indentation replaces braces.**
