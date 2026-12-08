# Stage 10 assessment

This assessment is best done in VS Code.

## Review questions

1. Why is `python -m pip` safer than `pip`?
2. What goes in `requirements.txt`, and what goes in `.gitignore`?
3. What is the difference between a formatter and a linter?
4. Name three kinds of case that a good set of tests covers.
5. Where do passwords and API keys belong?
6. Why open a pull request when you work alone?

## Debugging

A classmate's project has these problems. What would you change?

```text
my project/
├── .venv/                  (committed to Git)
├── data.csv                (edited by hand, original lost)
├── final.py
├── final2.py
├── final2_FIXED.py         (contains API_KEY = "sk-...")
└── random.py               (import random stopped working)
```

## Mini-project: a professional package

**Problem.** Turn some of your own code into a small package that a stranger could install, trust and improve. Choose a project from Stage 15, or your DNA toolkit.

**Requirements**

- [ ] A clear structure, with `src/`, `tests/`, `README.md`, `LICENSE` and `.gitignore`
- [ ] A `pyproject.toml`, so that `python -m pip install --editable .` works
- [ ] At least 8 tests, including an edge case, an expected error and one integration test
- [ ] Docstrings and type hints on every public function
- [ ] Nothing reported by `ruff check .`
- [ ] At least one `logging` message, and no secrets
- [ ] Developed on a branch, and merged through a pull request
- [ ] A GitHub Actions workflow with a green tick

**Test it.** Delete your environment. Clone the repository into a new folder, follow your own README, and run the tests. If that works, you've done it.

**Extension.** Make a release, and add a changelog.

**Ready to move on?** You now work the way professional developers do. Check the [roadmap](../README.md#learning-roadmap) for the next stage. See the [solutions](../solutions/10-development-tools.md) for answers to the questions.
