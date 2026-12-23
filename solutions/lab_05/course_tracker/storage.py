import json
from dataclasses import asdict
from datetime import date, datetime
from pathlib import Path
from .models import Student, Laboratory, Submission
from .services import Course
import csv
from .exceptions import ValidationError

def course_to_dict(course: Course) -> dict:
    students = []

    for student in course.students.values():
        data = asdict(student)
        data["registered_at"] = student.registered_at.isoformat()
        students.append(data)

    laboratories = []

    for laboratory in course.laboratories.values():
        data = asdict(laboratory)
        data["deadline"] = laboratory.deadline.isoformat()
        data["tags"] = list(laboratory.tags)
        laboratories.append(data)

    submissions = []

    for submission in course.submissions:
        data = asdict(submission)
        data["submitted_at"] = submission.submitted_at.isoformat()
        submissions.append(data)

    return {
        "students": students,
        "laboratories": laboratories,
        "submissions": submissions
    }

def dict_to_course(data: dict) -> Course:
    course = Course()

    for item in data["students"]:
        student_data = item.copy()
        student_data["registered_at"] = date.fromisoformat(
            student_data["registered_at"]
        )
        student = Student(**student_data)
        course.add_student(student)

    for item in data["laboratories"]:
        laboratory_data = item.copy()
        laboratory_data["deadline"] = date.fromisoformat(laboratory_data["deadline"])
        laboratory_data["tags"] = set(laboratory_data["tags"])
        laboratory = Laboratory(**laboratory_data)
        course.add_laboratory(laboratory)

    for item in data["submissions"]:
        submission_data = item.copy()
        submission_data["submitted_at"] = datetime.fromisoformat(
            submission_data["submitted_at"]
        )
        course.submissions.append(Submission(**submission_data))
    return course

def save_course(course: Course, path: str) -> None:
    data = course_to_dict(course)

    path = Path(path)
    temp_path = path.with_suffix(".json.tmp")

    with open(temp_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    temp_path.replace(path)

def load_course(path: str) -> Course:
    path = Path(path)

    if not path.exists():
        return Course()

    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return dict_to_course(data)

def import_students(course: Course, path: str) -> dict:
    accepted = 0
    rejected = 0
    errors = []

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for number, row in enumerate(reader, start=2):
            try:
                student = Student(
                    row["student_id"],
                    row["full_name"],
                    row["group"]
                )
                course.add_student(student)
                accepted += 1

            except (ValidationError, KeyError, TypeError, AttributeError) as error:
                rejected += 1
                errors.append(f"Строка {number}: {error}")

    return {
        "accepted": accepted,
        "rejected": rejected,
        "errors": errors
    }

def import_submissions(course: Course, path: str) -> dict:
    accepted = 0
    rejected = 0
    errors = []

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for number, row in enumerate(reader, start=2):
            try:
                course.submit(
                    row["student_id"],
                    row["laboratory_id"],
                    float(row["score"]),
                    row.get("comment") or ""
                )
                accepted += 1

            except (ValidationError, ValueError, KeyError, TypeError) as error:
                rejected += 1
                errors.append(f"Строка {number}: {error}")

    return {
        "accepted": accepted,
        "rejected": rejected,
        "errors": errors
    }

def export_json(course: Course, path: str) -> None:
    data = course.student_reports()

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def export_csv(course: Course, path: str) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fields = [
        "full_name",
        "attempts",
        "best_score",
        "average_score",
        "completed",
        "total_labs",
        "missing_labs"
    ]

    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for report in course.iter_student_reports():
            report["missing_labs"] = ", ".join(report["missing_labs"])
            writer.writerow(report)

