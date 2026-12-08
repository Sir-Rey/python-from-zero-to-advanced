# Publishing and maintaining a repository

This page explains how this repository is kept up to date. You can use the same steps for your own projects.

## Put a new project on GitHub

**In VS Code:** open the folder, open **Source Control** (`Ctrl+Shift+G`), click **Initialize Repository**, commit, then click **Publish Branch** and choose private or public.

**With commands**, after you have created an empty repository on GitHub:

```console
git init --initial-branch=main
git add .
git commit -m "Add first version"
git remote add origin https://github.com/YOUR-NAME/YOUR-REPOSITORY.git
git push --set-upstream origin main
```

## Change something

1. Click **Sync Changes** to get the latest version.
2. Make a branch, such as `fix-loop-lesson`.
3. Edit the **lesson** (`.md`), not the notebook.
4. Rebuild the notebooks: `python tools/make_notebooks.py`
5. Run the checks: `python tools/check_lessons.py`
6. Commit, push, and open a pull request. GitHub runs the same checks on Windows and Linux.
7. Merge when the tick is green.

A small spelling correction can be made on GitHub itself with the pencil icon. But the notebooks then need rebuilding, so the check will fail until someone does it.

## Keep it healthy

| When | What |
|---|---|
| Every few months | Run the **Check lessons** workflow (**Actions** tab, **Run workflow**). New library versions can change results |
| Once a year | Click through the outside links, and consider a newer Python version |
| When someone opens an issue | Thank them, repeat the problem, fix it on a branch |
| After larger changes | Update `CHANGELOG.md`, and create a release |

## Update to a newer Python

1. Change `python-version` in `.github/workflows/check.yml` on a branch.
2. Read the failures. Usually only the wording of error messages has changed.
3. Update the lessons, and the badge in the README.

## Never commit

Passwords, API keys, personal data, data you aren't allowed to share, or `.venv`. If a secret slips through, cancel it at once. Deleting the file isn't enough.
