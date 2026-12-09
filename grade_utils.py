"""Grade helpers for the 5.00 GPA scale."""


def letter_grade(gpa):
    """Convert a GPA out of 5.00 into a letter grade (A, B, C, D or F)."""
    if gpa >= 4.50:
        return "A"
    elif gpa >= 3.50:
        return "B"
    elif gpa >= 2.50:
        return "C"
    elif gpa >= 1.50:
        return "D"
    else:
        return "F"
