import pytest
from datetime import date

from course_tracker.models import Student, Laboratory, Submission
from course_tracker.exceptions import ValidationError


def test_student_is_created():
    student = Student("s001", "Анна Смирнова", "P3120")

    assert student.student_id == "s001"
    assert student.full_name == "Анна Смирнова"
    assert student.group == "P3120"
    assert student.active is True

def test_student_empty_id():
    with pytest.raises(ValidationError):
        Student("", "Анна Смирнова", "P3120")

def test_student_empty_name():
    with pytest.raises(ValidationError):
        Student("s100", "", "P3120")

def test_student_id_with_spaces():
    with pytest.raises(ValidationError):
        Student("s 100", "Анна", "P3120")

def test_laboratory_is_created():
    laboratory = Laboratory("lab_01", "Основы Python", "Базовые типы данных", 100, date(2026, 12, 25), {"Python", " python ", "Types"})
    assert laboratory.laboratory_id == "lab_01"
    assert laboratory.title == "Основы Python"
    assert laboratory.description == "Базовые типы данных"
    assert laboratory.max_score == 100
    assert laboratory.deadline == date(2026, 12, 25)
    assert laboratory.tags == {"python", "types"}





