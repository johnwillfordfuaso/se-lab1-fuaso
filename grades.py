def average(grades):
    """Return the average of a list of numbers.

    Lab rule: an empty list returns 0 instead of raising an error.
    """
    if not grades:  # empty list -> avoid dividing by zero
        return 0
    return sum(grades) / len(grades)
