import pytest
from student_service import add_student, calculate_average


def test_add_student_success():
    students = []
    result = add_student(students, "Ali Valiyev", 18, "ali@example.com")
    assert len(students) == 1
    assert result["name"] == "Ali Valiyev"


def test_add_student_empty_name_raises_error():
    students = []
    with pytest.raises(ValueError, match="ism"):
        add_student(students, "   ", 18, "ali@example.com")
    assert len(students) == 0


def test_add_student_underage_raises_error():
    students = []
    with pytest.raises(ValueError, match="16"):
        add_student(students, "Jasur", 15, "jasur@example.com")


def test_add_student_invalid_email_raises_error():
    students = []
    with pytest.raises(ValueError, match="Email"):
        add_student(students, "Malika", 20, "malika_example.com")


def test_calculate_average_success():
    assert calculate_average([80, 90, 100]) == 90.0


def test_calculate_average_empty_list_raises_error():
    with pytest.raises(ValueError):
        calculate_average([])
