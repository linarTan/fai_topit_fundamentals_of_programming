import pytest
from datetime import date

from course_tracker.models import Student, Laboratory
from course_tracker.services import Course
from course_tracker.exceptions import ValidationError

def test_duplicate_student():
    course = Course()
    student = Student("s001", "Анна", "P3120")

    course.add_student(student)

    with pytest.raises(ValidationError):
        course.add_student(student)

def test_invalid_score():
    course = Course()
    course.add_student(Student("s100", "Анна", "P3120"))
    course.add_laboratory(
        Laboratory(
            "lab_01",
            "Основы Python",
            "Базовые типы данных",
            100,
            date(2026, 12, 25),
            {"python", "types"}
        )
    )
    with pytest.raises(ValidationError):
        course.submit("s100", "lab_01", 101)

def test_best_score():
    course = Course()
    course.add_student(Student("s001", "Анна", "P3120"))

    course.add_laboratory(
        Laboratory(
            "lab_01", "Python", "Основы Python",
            100, date(2026, 12, 25), {"python"}
        )
    )

    course.submit("s001", "lab_01", 60)
    course.submit("s001", "lab_01", 90)
    course.submit("s001", "lab_01", 75)

    assert len(course.submissions) == 3
    assert course.best_score("s001") == 90

def test_average_score():
    course = Course()
    course.add_student(Student("s001", "Анна", "P3120"))
    course.add_student(Student("s002", "Коля", "P3120"))
    course.add_student(Student("s003", "Жанна", "P3120"))

    course.add_laboratory(
        Laboratory(
            "lab_01", "Python", "Основы Python",
            100, date(2026, 12, 25), {"python"}
        )
    )

    course.submit("s001", "lab_01", 60)
    course.submit("s001", "lab_01", 90)
    course.submit("s001", "lab_01", 75)
    course.submit("s002", "lab_01", 80)

    assert course.average_score("s001") == 75
    assert course.average_score("s002") == 80
    assert course.average_score("s003") == 0
    with pytest.raises(ValidationError):
        course.average_score("s004")

def test_missing_labs():
    course = Course()
    course.add_student(Student("s001", "Анна", "P3120"))

    course.add_laboratory(
        Laboratory(
            "lab_01", "Python", "Основы Python",
            100, date(2026, 12, 25), {"python"}
        )
    )

    course.add_laboratory(
        Laboratory(
            "lab_02", "Python", "Основы Python",
            100, date(2026, 12, 26), {"python"}
        )
    )

    course.submit("s001", "lab_01", 60)
    course.submit("s001", "lab_02", 80)
    assert set(course.missing_labs("s001")) == {"lab_01", "lab_02"}

    # Принята первая работа
    course.submissions[0].status = "accepted"
    assert course.missing_labs("s001") == ["lab_02"]

    # Приняты обе работы
    course.submissions[1].status = "accepted"
    assert course.missing_labs("s001") == []

def test_course_iteration():
    course = Course()
    course.add_student(Student("s001", "Анна", "P3120"))
    course.add_student(Student("s002", "Иван", "P3120"))

    it1 = iter(course)
    it2 = iter(course)

    assert next(it1).student_id == "s001"
    assert next(it1).student_id == "s002"
    assert next(it2).student_id == "s001"

    assert list(course) == list(course)


