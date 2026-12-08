# Solutions: Stage 10

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: Packages and pip

<details><summary>Show answers</summary>

1. A module is one `.py` file. A package is a folder of modules.
2. `python -m pip install opencv-python`.
3. Use the `installed` function from the lesson: `for name in ["pandas", "numpy", "pytest"]: print(name, installed(name) or "missing")` (on two lines).
4. Look on the left side of the project page. The answer changes over time.
5. Compare the version numbers as tuples, not as text:

```python
import re
from importlib.metadata import PackageNotFoundError, version


def as_numbers(text):
    return tuple(int(part) for part in re.findall(r"\d+", text)[:3])


def check_requirements(requirements):
    problems = []
    for name, minimum in requirements.items():
        try:
            found = version(name)
        except PackageNotFoundError:
            problems.append(f"{name} is missing")
            continue
        if as_numbers(found) < as_numbers(minimum):
            problems.append(f"{name} is too old")
    return problems


print(check_requirements({"pytest": "8.0", "no-such-package-xyz": "1.0"}))
print(check_requirements({"pytest": "999.0"}))
```

Output:

```text
['no-such-package-xyz is missing']
['pytest is too old']
```

</details>

## Lesson 2: Environments and requirements

<details><summary>Show answers</summary>

1. Any version from 2 up to, but not including, 3.
2. No. It's large and tied to your computer. List it in `.gitignore`.
3. In the terminal: `python -m pip install requests`, then write `requests` and its version in `requirements.txt`.
4. Remember the `"rb"` mode if you read from a file:

```python
import tomllib

settings = tomllib.loads('[project]\nname = "demo"\nrequires-python = ">=3.11"\n')
print(settings["project"]["requires-python"])
```

Output:

```text
>=3.11
```

5. Create a new environment, then run `python -m pip install -r requirements.txt` and `python -c "import requests"`. No message means it worked.

</details>

## Lesson 3: Project structure

<details><summary>Show answers</summary>

1. An `__init__.py` file. (Python can also import folders without one, but including it avoids surprises.)
2. It's your only proof of what was measured, and everything else can be rebuilt from it.
3 and 4. The import in `__init__.py` makes the shorter form work:

```python
from pathlib import Path

package = Path("plant_tools")
package.mkdir(exist_ok=True)
(package / "convert.py").write_text("def cm_to_m(cm):\n    return cm / 100\n", encoding="utf-8")
(package / "__init__.py").write_text("from plant_tools.convert import cm_to_m\n", encoding="utf-8")

from plant_tools import cm_to_m

print(cm_to_m(158))
```

Output:

```text
1.58
```

5. If the import fails, check that the notebook uses the environment in which you installed the package.

</details>

## Lesson 4: Clean code

<details><summary>Show answers</summary>

1. `class SoilSample`, `def get_height()` and `MAX_HEIGHT = 400`.
2. A formatter changes the layout. A linter points out possible mistakes.
3. This depends on your project.
4. Test the old and the new version on the same data:

```python
def g(l):
    r = []
    for i in range(0, len(l)):
        if l[i] != None:
            if l[i] > 0:
                r.append(l[i] * 0.01)
    return r


CM_TO_M = 0.01


def positive_heights_in_metres(heights_cm):
    """Return the valid heights, converted to metres."""
    return [height * CM_TO_M for height in heights_cm if height is not None and height > 0]


data = [150, None, -5, 0, 98.5]
assert g(data) == positive_heights_in_metres(data)
print("same results")
```

Output:

```text
same results
```

5. Look for blocks with a comment above them. Each is often a function waiting to be named.

</details>

## Lesson 5: Testing with pytest

<details><summary>Show answers</summary>

1. No. The name must start with `test`.
2. Decimals are stored approximately, so `==` can fail by a tiny amount.
3 and 4. The table contains two well-known points, and -40, where both scales agree:

```python
import subprocess
import sys
from pathlib import Path

Path("test_temperature.py").write_text(
    '''
import pytest


def to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


@pytest.mark.parametrize("fahrenheit, celsius", [(32, 0), (212, 100), (-40, -40)])
def test_to_celsius(fahrenheit, celsius):
    assert to_celsius(fahrenheit) == pytest.approx(celsius)
''',
    encoding="utf-8",
)
command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "test_temperature.py"]
print("3 passed" in subprocess.run(command, capture_output=True, text=True).stdout)
```

Output:

```text
True
```

5. Good test values are 4.9, 5, 19.9, 20, 49.9 and 50: just below and exactly on each edge.

</details>

## Lesson 6: Better tests

<details><summary>Show answers</summary>

1. An empty temporary folder, as a `Path`.
2. A unit test.
3 and 4. The fixture returns the path of the file it created:

```python
import subprocess
import sys
from pathlib import Path

Path("test_files.py").write_text(
    '''
import pytest


def save_lines(path, items):
    path.write_text("".join(f"{item}\\n" for item in items), encoding="utf-8")


def test_save_lines(tmp_path):
    path = tmp_path / "items.txt"
    save_lines(path, [1, 2])
    assert path.read_text(encoding="utf-8") == "1\\n2\\n"


@pytest.fixture
def csv_path(tmp_path):
    path = tmp_path / "trial.csv"
    path.write_text("plot,t\\n1,4.2\\n", encoding="utf-8")
    return path


def test_has_header(csv_path):
    assert csv_path.read_text(encoding="utf-8").startswith("plot,t")


def test_has_two_lines(csv_path):
    assert len(csv_path.read_text(encoding="utf-8").splitlines()) == 2
''',
    encoding="utf-8",
)
command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "test_files.py"]
print("3 passed" in subprocess.run(command, capture_output=True, text=True).stdout)
```

Output:

```text
True
```

5. Unit tests: `column_type`, `is_number` and `summarise_column`. Integration test: write a small CSV to `tmp_path`, call `analyse`, and check the printed text with `capsys`.

</details>

## Lesson 7: Logging and configuration

<details><summary>Show answers</summary>

1. `INFO`.
2. In an environment variable, a `.env` file that Git ignores, or Colab's Secrets.
3. Catch only the error you expect:

```python
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s", stream=sys.stdout, force=True)
for number in [10, 0, 5]:
    try:
        logging.info("100 / %d = %.1f", number, 100 / number)
    except ZeroDivisionError:
        logging.error("cannot divide by %d", number)
```

Output:

```text
INFO: 100 / 10 = 10.0
ERROR: cannot divide by 0
INFO: 100 / 5 = 20.0
```

4. Load the file with `tomllib`, then use `[h for h in heights if limits["min"] <= h <= limits["max"]]`.
5. Each handler has its own level:

```python
import logging
import sys
from pathlib import Path

logger = logging.getLogger("two_handlers")
logger.setLevel(logging.DEBUG)
logger.propagate = False

screen = logging.StreamHandler(sys.stdout)
screen.setLevel(logging.WARNING)
to_file = logging.FileHandler("all.log", mode="w", encoding="utf-8")
logger.handlers = [screen, to_file]

logger.info("only in the file")
logger.warning("in both")
to_file.close()
print(Path("all.log").read_text(encoding="utf-8").splitlines())
```

Output:

```text
in both
['only in the file', 'in both']
```

</details>

## Lesson 8: Git workflows

<details><summary>Show answers</summary>

1. The main branch stays in working order while you experiment.
2. Say what changed, for example `Update sowing dates for block 3`.
3. After merging, switch back to `main` and click **Sync Changes**.
4. Look for the `<<<<<<<` markers, choose or combine the versions, then stage and commit.
5. Thank you! Small corrections are very welcome.

</details>

## Lesson 9: Documentation and automation

<details><summary>Show answers</summary>

1. What is it? How do I install it? How do I use it? What will I get? May I use it?
2. At every push and every pull request.
3. Put the `>>>` example and its exact result in the docstring. Then run `python -m pytest --doctest-modules`.
4. Wherever your friend hesitates, the README needs a sentence.
5. Click the red cross, then the failed step, to read the same report that you'd see in your own terminal.

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. It always uses the pip that belongs to the Python you are running.
2. `requirements.txt` lists the packages the project needs. `.gitignore` lists files Git should leave out, such as `.venv/`, `.env` and results.
3. A formatter fixes the layout. A linter finds suspicious code.
4. Normal cases, edge cases and bad input. Old bugs are a good fourth.
5. Outside the code: in environment variables, or a secrets tool.
6. You see all your changes in one place, the tests run before you merge, and you keep a record of why.

**Debugging**

- Remove `.venv` from Git, and add it to `.gitignore`.
- Keep original data in `data/raw`, and change it only with code.
- Use one `analysis.py`. Git keeps the old versions.
- **Cancel the API key at once**, then move the new one to an environment variable.
- Rename `random.py`, because it hides Python's own module.
- Avoid the space in the folder name.
- Add a README, a `requirements.txt` and tests.

</details>
