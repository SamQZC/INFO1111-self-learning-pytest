def is_valid_student_id(student_id):
    """
    Return True if student_id is a string containing exactly 9 digits.
    """
    return isinstance(student_id, str) and len(student_id) == 9 and student_id.isdigit()


def is_valid_usyd_email(email):
    """
    Return True if email is a valid University of Sydney student email.
    """
    if not isinstance(email, str):
        return False

    if email.count("@") != 1:
        return False

    username, domain = email.split("@")

    return username != "" and domain == "uni.sydney.edu.au"


def is_valid_preferred_name(name):
    """
    Return True if preferred name is a non-empty string after trimming spaces.
    """
    return isinstance(name, str) and name.strip() != ""


def validate_profile(student_id, email, preferred_name):
    """
    Return True only if all profile fields are valid.
    """
    return (
        is_valid_student_id(student_id)
        and is_valid_usyd_email(email)
        and is_valid_preferred_name(preferred_name)
    )