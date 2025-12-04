# This module contains functions to lazily generate student data.

def student_generator(student_list, major):
    """
    Generate student records filtered by major lazily for memory efficiency
    using a Python *generator expression*.

    Args:
        student_list: An iterable of student tuples (ID, Name, Major).
        major: The major to filter students by (string).

    Returns:
        A generator expression that yields only students whose major matches
        the given major (case insensitive).
    """
    target = major.lower()  # Normalize once for case-insensitive comparison

    # Generator expression: produces one matching student at a time
    return (student for student in student_list if student[2].lower() == target)
