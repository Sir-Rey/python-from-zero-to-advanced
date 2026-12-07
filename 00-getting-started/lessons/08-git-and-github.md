# Lesson 8: Git and GitHub basics

## Learning objectives

- Explain the difference between Git and GitHub.
- Save a version of your work with Git.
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

## Set up once

Install Git from [git-scm.com](https://git-scm.com/), then open a new terminal and tell it who you are:

```console
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Commits you push to a public repository show this email address. GitHub can give you a private "noreply" address instead, under **Settings > Emails**.

## The everyday cycle

In your practice folder:

```console
git init
git add first_script.py
git commit -m "Add my first Python script"
git status
```

**Line by line**

1. `git init` starts tracking this folder. Do this once per project.
2. `git add` chooses what goes into the next snapshot.
3. `git commit` takes the snapshot. The text after `-m` is the message.
4. `git status` shows what has changed since. Use it whenever you're unsure.

## Get your own copy of this course

On the course's GitHub page, click **Fork**. That makes a copy under your own account, where you can tick off the [progress tracker](../../progress/progress-tracker.md) and save your answers.

## Common mistakes

- **Committing passwords or private data.** Deleting them later does not remove them from the history.
- **Vague messages** such as "stuff". Prefer "Fix average height calculation".
- **Running `git init` in your whole Documents folder.** Use it in one project folder.

## Practical applications

Journals increasingly ask for analysis code. A tidy GitHub repository lets you share it with one link.

## Exercises

**Level 1**

1. Can you use Git without GitHub? Why?
2. Put these in order: commit, add, edit the file, push.

**Level 2**

3. Create a repository in your practice folder and commit `first_script.py`. Change the script, commit again, then run `git log --oneline`. How many commits are there?

## Challenge

4. Fork this repository, tick off Stage 00 in the progress tracker using GitHub's pencil icon, and commit the change.

## Summary

Edit, add, commit, push. Git keeps the history on your computer, and GitHub keeps a copy online. Stage 10 returns to Git in more depth.

## Further reading

- [Pro Git, a free book](https://git-scm.com/book/en/v2) (chapters 1 and 2)
- [GitHub: Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world)

[← Previous](07-first-errors.md) | [Stage overview](../README.md) | [Next: Stage 00 assessment →](../assessment.md)
