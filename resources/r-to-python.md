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
| Vector or list | `c(1, 2, 3)` | `[1, 2, 3]` |
| Add to the end | `x <- c(x, 4)` | `x.append(4)` |
| First three items | `head(x, 3)` | `x[:3]` |
| Named values | `list(a = 1)` | `{"a": 1}` |
| Look up by name | `x[["a"]]` | `x["a"]` |
| Is it in there? | `3 %in% x` | `3 in x` |
| Unique values | `unique(x)` | `set(x)` |
| Sort, largest first | `sort(x, decreasing = TRUE)` | `sorted(x, reverse=True)` |
| Apply to each item | `sapply(x, f)` | `[f(item) for item in x]` |
| Define a function | `f <- function(x) x + 1` | `def f(x): return x + 1` |
| Load a toolbox | `library(stats)` | `import statistics` |
| Read a CSV | `read.csv("x.csv")` | `csv.DictReader(file)` (pandas later) |
| List files | `list.files(pattern = "csv$")` | `Path(".").glob("*.csv")` |
| Build a path | `file.path("data", "x.csv")` | `Path("data") / "x.csv"` |
| Handle an error | `tryCatch(..., error = ...)` | `try:` and `except ValueError:` |
| Stop with an error | `stop("message")` | `raise ValueError("message")` |
| Missing value | `NA` | `None` |
| Real copy | `b <- a` | `b = copy.deepcopy(a)` |
| All pairs | `combn(x, 2)` | `itertools.combinations(x, 2)` |
| Running total | `cumsum(x)` | `itertools.accumulate(x)` |
| Find a pattern | `str_extract_all(x, "\\d+")` | `re.findall(r"\d+", x)` |
| Replace a pattern | `gsub(a, b, x)` | `re.sub(a, b, x)` |
| Read a date | `as.Date("2026-06-14")` | `date.fromisoformat("2026-06-14")` |
| Count values | `table(x)` | `collections.Counter(x)` |
| Install a package | `install.packages("x")` | `python -m pip install x` |
| Test | `expect_equal(a, b)` | `assert a == b` (pytest) |
| Run a script | `Rscript file.R` | `python file.py` |

## Data analysis

| Task | R (tidyverse) | Python (pandas) |
|---|---|---|
| Read a CSV | `read_csv("x.csv")` | `pd.read_csv("x.csv")` |
| Structure, summary | `str(d)`, `summary(d)` | `d.info()`, `d.describe()` |
| Filter rows | `filter(d, x > 4)` | `d[d["x"] > 4]` |
| Choose columns | `select(d, a, b)` | `d[["a", "b"]]` |
| New column | `mutate(d, y = x * 2)` | `d.assign(y=d["x"] * 2)` |
| Summarise groups | `group_by(g) \|> summarise(mean(x))` | `d.groupby("g")["x"].mean()` |
| Join | `left_join(a, b)` | `a.merge(b, how="left")` |
| Wide to long | `pivot_longer()` | `d.melt()` |
| t-test | `t.test(a, b)` | `stats.ttest_ind(a, b, equal_var=False)` |
| Linear model | `lm(y ~ x, d)` | `smf.ols("y ~ x", d).fit()` |
| Scatter plot | `ggplot(d, aes(x, y, colour = g)) + geom_point()` | `sns.scatterplot(d, x="x", y="y", hue="g")` |

## Seven differences that catch R users

1. **Python counts from 0.** The first item is `x[0]`.
2. **The end is left out.** `x[0:3]` gives items 0, 1 and 2.
3. **`x[-1]` is the last item**, not "everything except the first".
4. **Indentation replaces braces.**
5. **Lists don't do arithmetic item by item.** `[1, 2] * 2` is `[1, 2, 1, 2]`.
6. **Functions need `return`.** Without it, you get `None`.
7. **`b = a` doesn't copy a list or dictionary.** Both names refer to the same object.
