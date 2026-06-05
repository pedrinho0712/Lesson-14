# This function checks if a grade is passing
def is_passing(grade):

    if grade < 0:
        raise ValueError("Grade cannot be negative")

    return grade >= 60