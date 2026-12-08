"""Run the code blocks in every Markdown file and check internal links.

Usage: python tools/check_lessons.py
The block labels are described in CONTRIBUTING.md.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = "@@ the code being checked starts here @@"

BLOCK = re.compile(
    r"(?:<!-- stdin: (?P<stdin>.*?) -->\n)?"
    r"^```python(?P<label>[^\n]*)\n(?P<code>.*?)^```\n"
    r"(?:\nOutput[^\n]*:\n\n```text\n(?P<output>.*?)^```)?",
    re.DOTALL | re.MULTILINE,
)
# Blocks with these labels are shown to the reader but not run by the checker.
NOT_RUN = {"exercise", "download"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FENCE = re.compile(r"^```.*?^```", re.DOTALL | re.MULTILINE)

# Show typed input on screen, as a real terminal would.
ECHO_INPUT = """\
import builtins, sys
_real_input = builtins.input
def _input(prompt=""):
    value = _real_input(prompt)
    print(value)
    return value
builtins.input = _input
exec(compile(open(sys.argv[1], encoding="utf-8").read(), "lesson.py", "exec"))
"""


def run(code, stdin):
    with tempfile.TemporaryDirectory() as folder:
        shutil.copytree(ROOT / "datasets", folder, dirs_exist_ok=True)
        script = Path(folder) / "lesson.py"
        script.write_text(code, encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-X", "utf8", "-c", ECHO_INPUT, str(script)],
            input="\n".join(stdin.split("|")) + "\n" if stdin else "",
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=300,
            env={
                **os.environ,
                "MPLBACKEND": "Agg",
                "PYTHONWARNINGS": "ignore",
                "OMP_NUM_THREADS": "1",
            },
            cwd=folder,
            check=False,
        )


def tidy(text):
    """Ignore spaces at the ends of lines, which editors often remove."""
    return [line.rstrip() for line in text.rstrip().splitlines()]


def check_block(match, earlier):
    """Return a description of the problem, or None if the block is fine.

    earlier is the code that a "continue" block carries on from.
    """
    labels = set(match["label"].split())
    if labels & NOT_RUN:
        return None
    if labels - {"error", "continue"}:
        return f"unknown label {match['label'].strip()!r}"
    code = match["code"]
    if "continue" in labels:
        code = f"{earlier}\nprint({MARK!r})\n{code}"
    try:
        result = run(code, match["stdin"])
    except subprocess.TimeoutExpired:
        return "did not finish within 300 seconds"
    expected = match["output"]
    stdout = result.stdout.split(MARK + "\n")[-1]

    if "error" in labels:
        if result.returncode == 0:
            return "expected an error, but the code ran"
        if expected is None:
            return "an error block needs an Output block"
        actual_line = result.stderr.strip().splitlines()[-1]
        expected_line = expected.strip().splitlines()[-1]
        if actual_line != expected_line:
            return f"expected {expected_line!r}, got {actual_line!r}"
        return None

    if result.returncode != 0:
        return result.stderr.strip()
    if expected is not None and tidy(stdout) != tidy(expected):
        return f"expected:\n{expected}\ngot:\n{stdout}"
    return None


def heading_anchors(path):
    text = FENCE.sub("", path.read_text(encoding="utf-8"))
    headings = re.findall(r"^#+ (.+)$", text, re.MULTILINE)
    return {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings}


def check_links(path, text):
    for target in LINK.findall(re.sub(r"`[^`\n]*`", "", FENCE.sub("", text))):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        file_part, _, anchor = target.partition("#")
        linked = (path.parent / file_part).resolve() if file_part else path
        if not linked.exists():
            yield f"broken link: {target}"
        elif anchor and anchor not in heading_anchors(linked):
            yield f"missing heading: {target}"


def collect_blocks(text):
    """Return each block with the code that it continues from."""
    blocks = []
    earlier = ""
    for match in BLOCK.finditer(text):
        labels = set(match["label"].split())
        blocks.append((match, earlier))
        if not labels:
            earlier = match["code"]
        elif labels == {"continue"}:
            earlier += "\n" + match["code"]
    return blocks


def check_example(path):
    result = run(path.read_text(encoding="utf-8"), None)
    return result.stderr.strip() if result.returncode != 0 else None


def main():
    problems = []
    jobs = []
    files = [p for p in sorted(ROOT.rglob("*.md")) if ".venv" not in p.parts]
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        for path in files:
            text = path.read_text(encoding="utf-8")
            name = path.relative_to(ROOT).as_posix()
            problems.extend(f"{name}: {p}" for p in check_links(path, text))
            for match, earlier in collect_blocks(text):
                if not set(match["label"].split()) & NOT_RUN:
                    line = text.count("\n", 0, match.start("code"))
                    jobs.append(
                        (f"{name}:{line}", pool.submit(check_block, match, earlier))
                    )
        blocks = len(jobs)
        for path in sorted(ROOT.glob("[0-9][0-9]-*/examples/*.py")):
            jobs.append((path.name, pool.submit(check_example, path)))
        problems.extend(
            f"{place}: {job.result()}" for place, job in jobs if job.result()
        )

    for problem in problems:
        print(problem, end="\n\n")
        if "GITHUB_ACTIONS" in os.environ:
            print("::error::" + problem[-900:].replace("%", "%25").replace("\n", "%0A"))
    print(f"{len(files)} files, {blocks} code blocks run, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
