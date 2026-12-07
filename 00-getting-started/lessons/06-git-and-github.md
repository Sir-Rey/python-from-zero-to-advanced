# Lesson 6: Git and GitHub basics

## Learning objectives

- Explain the difference between Git and GitHub.
- Save a version of your work from VS Code.
- Get your own copy of this course.

## Introduction

You may know a folder containing `thesis_final.docx`, `thesis_final2.docx` and `thesis_REALLY_final.docx`. **Git** solves that problem. It keeps one copy of each file, along with its full history.

## The idea in plain English

- **Git** is a program on your computer that records versions.
- **GitHub** is a website that stores Git projects, so you can back them up and share them.
- A **repository** (or "repo") is a project folder that Git is tracking.
- A **commit** is a saved snapshot with a short message.
- To **push** is to send your commits to GitHub.

Git is like a lab notebook, and GitHub is the archive where a copy is kept.

## Why it matters

You can experiment freely, because you can always go back. Your work also survives a broken laptop.

## Get your own copy of this course

On the course's GitHub page, click **Fork**. That makes a copy under your own account, where you can tick off the [progress tracker](../../progress/progress-tracker.md). You can do this in the browser, with nothing to install.

## Save from Colab

Choose **File > Save a copy in GitHub**, pick your repository, write a short message and confirm. Colab makes the commit and sends it to GitHub in one step.

## Save from VS Code

**Once:** install Git from [git-scm.com](https://git-scm.com/) and restart VS Code. Then tell Git who you are. Choose **Terminal > New Terminal** and run these two lines with your own details:

```console
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Commits you push to a public repository show this email address. GitHub can give you a private "noreply" address instead, under **Settings > Emails**.

**Each time:**

1. Make a folder for your own practice files and open it in VS Code.
2. Open the **Source Control** panel (`Ctrl+Shift+G`). The first time, click **Initialize Repository**.
3. Click **+** next to each file you want to save. This is called **staging**.
4. Type a short message, such as "Add my first script", and click **Commit**.
5. Click **Publish Branch** (later, **Sync Changes**) to push to GitHub. VS Code asks you to sign in the first time. Choose a private repository unless you want others to see it.

<details>
<summary><b>Optional: the same steps as commands</b></summary>

```console
git init
git add first_script.py
git commit -m "Add my first script"
git status
```

`git init` starts tracking the folder, `git add` stages a file, `git commit` takes the snapshot, and `git status` shows what has changed since.

</details>

## Common mistakes

- **Committing passwords or private data.** Deleting them later does not remove them from the history.
- **Vague messages** such as "stuff". Prefer "Fix average height calculation".
- **Initializing your whole Documents folder.** Use one project folder.

## Practical applications

Journals increasingly ask for analysis code. A tidy GitHub repository lets you share it with one link.

## Exercises

**Level 1**

1. Can you use Git without GitHub? Why?
2. Put these in order: commit, stage, edit the file, push.

**Level 2**

3. Commit a script from VS Code, or a notebook from Colab. Change it and commit again. How many commits are there?

## Challenge

4. Fork this repository, tick off Stage 00 in the progress tracker using GitHub's pencil icon, and commit the change.

## Summary

Edit, stage, commit, push. Git keeps the history, and GitHub keeps a copy online. Stage 10 returns to Git in more depth.

## Further reading

- [VS Code: Source control](https://code.visualstudio.com/docs/sourcecontrol/overview)
- [GitHub: Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world)

[← Previous](05-first-errors.md) | [Stage overview](../README.md) | [Next: Stage 00 assessment →](../assessment.md)
