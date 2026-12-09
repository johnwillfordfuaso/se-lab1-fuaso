# AI Usage Log

## Entry 1 - Week 1 Lab

- **Tool:** GitHub Copilot Chat (VS Code, free plan, signed in as johnwillfordfuaso)
- **What I asked:**
  1. "Explain what git commit does in one sentence."
  2. "Write a Python function average(grades) that returns the average of a list of numbers."
- **What it gave me:**
  - For the first question: Copilot was slow and did not respond in time, so I did not use its answer. In my own understanding, git commit saves a snapshot of the staged changes to the repository history, together with a message describing the change.
  - For the second: an `average(grades)` function with a docstring ("Return the arithmetic mean of a non-empty list of numbers."). It raises `ValueError("grades must not be empty")` for an empty list and otherwise returns the mean.
- **What was wrong or missing:**
  The function worked for normal lists, but it did not follow the lab rule that an empty list returns 0. It raised a `ValueError` instead, so `test_empty_list` failed. Copilot chose its own rule because my prompt never said what to do with an empty list.
- **How I checked it:**
  I wrote tests in `test_grades.py` (normal list, single grade, empty list) and ran `python -m pytest`. Result: 3 passed, 1 failed (`test_empty_list` - `ValueError: grades must not be empty`). I also added my own test, `test_decimal_grades`, for decimal grades with a non-whole average, using `pytest.approx` for floating-point rounding.
- **What I changed:**
  I replaced `raise ValueError(...)` with `return 0` for the empty list, as the lab rule requires. After that, `python -m pytest` showed 4 passed.
- **Other AI use:**
  I used Claude to help set up the repo files and to troubleshoot Git, Python and OneDrive issues on my PC. I checked the final code and can explain each line of `grades.py` and `test_grades.py`.
- I used Claude to draft my README reflection, then edited it in my own words.
