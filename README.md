# se-lab1-fuaso

Software Engineering Laboratory (BSCS 3213L) · Lab 1: Set Up Your Development Environment

## About me

- **Name:** John Willford P. Fuaso
- **Section:** BSCS 3213L
- **School:** University of Perpetual Help System DALTA – Molino Campus, BSCS 3rd year
- **Goal for this course:** Build a complete, well-tested application from scratch while practicing clean architecture, proper Git workflows, and solid code documentation.

## Project idea

**Study Quest**: a browser-based interactive study tool where students solve quick coding and logic challenges to unlock levels and track their progress.
It helps computer science students who struggle with passive memorization by turning core concepts, like algorithms, SQL queries, and debugging, into short, hands-on practice rounds they can run right in their browser without any local setup.

## Setup

Output of the version checks from Part 2:

```text
$ git --version
git version 2.56.1.windows.2

$ python --version
Python 3.12.9

$ code --version
1.149.1
b26542a094470aaf60ce086474e7ff20588b3d0f
x64
```

Run the tests:

```bash
python -m pip install pytest
python -m pytest
```

## Reflection

**1. What did the AI get right, and what did it get wrong or leave out?**

Copilot's `average()` worked correctly for normal lists and a single grade, and it came with a clear docstring. It did not follow the lab rule for an empty list: it raised a `ValueError` instead of returning 0. My prompt never said what to do in that case, so Copilot picked its own rule.

**2. Why should you write tests before trusting AI-generated code?**

The AI's code looked correct, and I only found the empty-list problem because my test failed. Tests written from the requirements check the rules I actually need, not the rules the AI assumed. Without them I would have trusted code that behaves differently from what I expected.

**3. Why does it matter that your commits show your real name and email?**

My real name and GitHub email link each commit to my account, so my work is credited to me and my instructor can see who wrote what. It also shows a clear history of my own work, which matters for professional responsibility and for building a portfolio that employers may look at.
