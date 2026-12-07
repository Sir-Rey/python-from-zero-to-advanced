# Lesson 7 (optional): The terminal

## Learning objectives

- Explain what a terminal is.
- Find out which folder you are in, list its files and move to another folder.

## Introduction

A **terminal** is a window where you control the computer by typing instead of clicking. Anaconda Prompt, Command Prompt and PowerShell are all terminals. VS Code has one built in: choose **Terminal > New Terminal**. This course doesn't require it, but a handful of commands can be very useful.

## The idea in plain English

A terminal is always "standing" in one folder, called the **current directory** ("directory" is another word for folder). When you ask for a file, the terminal looks in that folder first.

## Why it matters

When people run scripts by typing commands, the most common error is "can't open file". Usually the file exists and the terminal is standing somewhere else.

## Syntax

A command is a name, often followed by what it should act on: `cd Documents` means "change directory to Documents".

| Task | Windows (Command or Anaconda Prompt) | macOS and Linux |
|---|---|---|
| Show where I am | `cd` | `pwd` |
| List the files here | `dir` | `ls` |
| Enter a folder | `cd foldername` | `cd foldername` |
| Go up one folder | `cd ..` | `cd ..` |
| Make a folder | `mkdir foldername` | `mkdir foldername` |
| Clear the screen | `cls` | `clear` |

## Simple example

```console
C:\Users\Ama> cd Documents
C:\Users\Ama\Documents> mkdir python-course
C:\Users\Ama\Documents> cd python-course
C:\Users\Ama\Documents\python-course>
```

**Line by line:** the part before `>` is the **prompt**. The computer writes it to show where you are, so you don't type it. First we enter `Documents`, then create a folder, then enter it. The last prompt confirms where we ended up.

## Common mistakes

- **Spaces in names.** `cd My Data` can fail. Write `cd "My Data"`, or name folders with hyphens: `my-data`.
- **Changing drives on Windows.** To move to drive D, use `cd /d D:\data`.
- **Typing the prompt itself.** Type only what comes after `>`.

To run a script, go to its folder and type `python first_script.py`.

**Two time-savers:** press `Tab` to complete a name, and the up arrow to bring back your last command.

## Practical applications

Lab servers and computing clusters often have no desktop at all. The terminal is the only way to use them.

> **Coming from R?** `cd` does the same job as `setwd()`, and `cd` alone (or `pwd`) matches `getwd()`.

## Exercises

**Level 1**

1. What does `cd ..` do?
2. You are in `C:\Users\Ama` and type `cd Documents`. Which folder are you in now?

**Level 2**

3. Using only the terminal, make a folder `python-course` in Documents, with a folder `practice` inside it. Finish standing in `practice`.

## Challenge

4. From `practice`, move to Documents with a single command. Hint: `..` can be used more than once.

## Summary

The terminal is always in one folder. Check where you are, list what's there, and move with `cd`.

## Further reading

- [Microsoft: cd command](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cd)

[← Previous](06-git-and-github.md) | [Stage overview](../README.md) | [Next: Environments →](08-environments.md)
