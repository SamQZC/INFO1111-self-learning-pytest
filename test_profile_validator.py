import pytest
from profile_validator import (
    is_valid_student_id,
    is_valid_usyd_email,
    is_valid_preferred_name,
    validate_profile,
)


def test_valid_student_id():
    assert is_valid_student_id("123456789") is True


def test_student_id_too_short():
    assert is_valid_student_id("12345") is False


def test_student_id_contains_letters():
    assert is_valid_student_id("12345abcd") is False


def test_student_id_as_integer_is_invalid():
    assert is_valid_student_id(123456789) is False


def test_valid_usyd_email():
    assert is_valid_usyd_email("student@uni.sydney.edu.au") is True


def test_email_with_wrong_domain_is_invalid():
    assert is_valid_usyd_email("student@gmail.com") is False


def test_email_without_username_is_invalid():
    assert is_valid_usyd_email("@uni.sydney.edu.au") is False


def test_email_without_at_symbol_is_invalid():
    assert is_valid_usyd_email("student.uni.sydney.edu.au") is False


def test_valid_preferred_name():
    assert is_valid_preferred_name("Sam") is True


def test_empty_preferred_name_is_invalid():
    assert is_valid_preferred_name("") is False


def test_spaces_only_preferred_name_is_invalid():
    assert is_valid_preferred_name("   ") is False


def test_valid_profile():
    assert validate_profile("123456789", "student@uni.sydney.edu.au", "Sam") is True


def test_invalid_profile_with_bad_student_id():
    assert validate_profile("12345", "student@uni.sydney.edu.au", "Sam") is False


def test_invalid_profile_with_bad_email():
    assert validate_profile("123456789", "student@gmail.com", "Sam") is False


def test_invalid_profile_with_empty_name():
    assert validate_profile("123456789", "student@uni.sydney.edu.au", "") is False