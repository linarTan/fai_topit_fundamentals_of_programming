from .models import Student, Laboratory, Submission
from .exceptions import ValidationError
from copy import deepcopy
from contextlib import contextmanager

class Course:
    def __init__(self):
        self.students: dict[str, Student] = {}
        self.laboratories: dict[str, Laboratory] = {}
        self.submissions: list[Submission] = []
        self._snapshot = None
        self._undo_history = []

    def add_student(self, student: Student) -> None:
        if student.student_id in self.students:
            raise ValidationError("Студент с таким ID уже существует")
        self.students[student.student_id] = student

    def add_laboratory(self, laboratory: Laboratory) -> None:
        if laboratory.laboratory_id in self.laboratories:
            raise ValidationError("Лабораторная с таким ID уже существует")

        self.laboratories[laboratory.laboratory_id] = laboratory

    def submit(self, student_id: str, laboratory_id: str, score: float, comment: str = "") -> Submission:
        if student_id not in self.students:
            raise ValidationError("Студент не найден")
        if laboratory_id not in self.laboratories:
            raise ValidationError("Лабораторная работа не найдена")
        max_score = self.laboratories[laboratory_id].max_score
        if not (0 <= score <= max_score):
            raise ValidationError("Балл выходит за допустимые пределы")
        attempt = 1

        for submission in self.submissions:
            if submission.student_id == student_id and submission.laboratory_id == laboratory_id:
                attempt += 1

        submission = Submission(
            student_id=student_id,
            laboratory_id=laboratory_id,
            attempt=attempt,
            score=score,
            comment=comment
        )
        self.submissions.append(submission)
        return submission

    def best_score(self, student_id: str) -> float:
        if student_id not in self.students:
            raise ValidationError("Студент не найден")
        best_score = 0
        for submission in self.submissions:
            if submission.student_id == student_id:
                best_score = max(best_score, submission.score)
        return best_score

    def average_score(self, student_id: str) -> float:
        if student_id not in self.students:
            raise ValidationError("Студент не найден")
        sum_ = 0
        count = 0
        for submission in self.submissions:
            if submission.student_id == student_id:
                sum_ += submission.score
                count += 1
        if count == 0:
            return 0
        return sum_ / count

    def missing_labs(self, student_id: str) -> list[str]:
        if student_id not in self.students:
            raise ValidationError("Студент не найден")
        lab_set = set()
        all_labs = set(self.laboratories)
        for submission in self.submissions:
            if submission.student_id == student_id and submission.status == "accepted":
                lab_set.add(submission.laboratory_id)
        return list(all_labs - lab_set)

    def get_submission(
            self,
            student_id: str,
            laboratory_id: str,
            attempt: int
    ) -> Submission:
        for submission in self.submissions:
            if submission.student_id == student_id and submission.laboratory_id == laboratory_id and submission.attempt == attempt:
                return submission

        raise ValidationError("Попытка не найдена")

    def accept_submission(
            self,
            student_id: str,
            laboratory_id: str,
            attempt: int
    ) -> None:
        submission = self.get_submission(student_id, laboratory_id, attempt)
        submission.status = "accepted"

    def reject_submission(
            self,
            student_id: str,
            laboratory_id: str,
            attempt: int,
            comment: str
    ) -> None:
        submission = self.get_submission(student_id, laboratory_id, attempt)
        submission.status = "rejected"
        submission.comment = comment

    def activate_student(self, student_id: str) -> None:
        if student_id not in self.students:
            raise ValidationError("Студент не найден")
        self.students[student_id].active = True


    def deactivate_student(self, student_id: str) -> None:
        if student_id not in self.students:
            raise ValidationError("Студент не найден")
        self.students[student_id].active = False

    def search_students(self, query: str) -> list[Student]:
        query = query.lower()
        stud = []
        for student in self.students.values():
            if query in student.full_name.lower():
                stud.append(student)
        return stud

    def search_laboratories(self, query: str) -> list[Laboratory]:
        query = query.lower()
        lab = []
        for laboratory in self.laboratories.values():
           if any(query in tag.lower() for tag in laboratory.tags) or query in laboratory.title.lower() or query in laboratory.description.lower():
               lab.append(laboratory)
        return lab

    def list_students(self, sort_by: str = "full_name") -> list[Student]:
        match sort_by:
            case "full_name":
                return sorted(self.students.values(), key=lambda student: student.full_name)

            case "group":
                return sorted(self.students.values(), key=lambda student: student.group)

            case "student_id":
                return sorted(self.students.values(), key=lambda student: student.student_id)

            case _:
                raise ValidationError("Неизвестный критерий сортировки")

    def get_student(self, student_id: str) -> Student:
        if student_id not in self.students:
            raise ValidationError("Студент не найден")
        return self.students[student_id]

    def get_laboratory(self, laboratory_id: str) -> Laboratory:
        if laboratory_id not in self.laboratories:
            raise ValidationError("Лабораторная работа не найдена")
        return self.laboratories[laboratory_id]

    def list_laboratories(self) -> list[Laboratory]:
        return list(self.laboratories.values())

    def history(self, student_id: str) -> list[Submission]:
        if student_id not in self.students:
            raise ValidationError("Студент не найден")
        submissions = []
        for submission in self.submissions:
            if submission.student_id == student_id:
                submissions.append(submission)
        return submissions

    def top_students(self, limit: int = 5) -> list[Student]:
        students = sorted(
            self.students.values(),
            key=lambda student: self.average_score(student.student_id),
            reverse=True
        )
        if limit <= 0:
            raise ValidationError("Количество должно быть положительным")

        if len(students) <= limit:
            return students

        student = students[limit - 1]
        min_score = self.average_score(student.student_id)
        return [student for student in students if self.average_score(student.student_id) >= min_score]

    def student_report(self, student_id: str) -> dict:
        student = self.get_student(student_id)
        missing = self.missing_labs(student_id)

        return {
            "full_name": student.full_name,
            "attempts": len(self.history(student_id)),
            "best_score": self.best_score(student_id),
            "average_score": self.average_score(student_id),
            "completed": len(self.laboratories) - len(missing),
            "total_labs": len(self.laboratories),
            "missing_labs": missing,
        }

    def group_report(self) -> dict:
        scores = [submission.score for submission in self.submissions]

        return {
            "students": len(self.students),
            "laboratories": len(self.laboratories),
            "attempts": len(self.submissions),
            "best_score": max(scores, default=0),
            "average_score": sum(scores) / len(scores) if scores else 0,
            "distribution": self.score_distribution(),
        }

    def laboratory_report(self, laboratory_id: str) -> dict:
        laboratory = self.get_laboratory(laboratory_id)

        scores = [
            submission.score
            for submission in self.submissions
            if submission.laboratory_id == laboratory_id
        ]

        return {
            "title": laboratory.title,
            "max_score": laboratory.max_score,
            "attempts": len(scores),
            "best_score": max(scores, default=0),
            "average_score": sum(scores) / len(scores) if scores else 0,
        }

    def score_distribution(self) -> dict[str, int]:
        distribution = {
            "0-49%": 0,
            "50-69%": 0,
            "70-89%": 0,
            "90-100%": 0
        }

        for submission in self.submissions:
            laboratory = self.laboratories[submission.laboratory_id]
            percent = submission.score / laboratory.max_score * 100

            if percent < 50:
                distribution["0-49%"] += 1
            elif percent < 70:
                distribution["50-69%"] += 1
            elif percent < 90:
                distribution["70-89%"] += 1
            else:
                distribution["90-100%"] += 1

        return distribution

    def missing_report(self) -> dict[str, list[str]]:
        result = {}

        for student_id in self.students:
            missing = self.missing_labs(student_id)

            if missing:
                result[student_id] = missing

        return result

    def __len__(self) -> int:
        return len(self.students)

    def __iter__(self):
        return iter(self.students.values())

    def __contains__(self, student_id: str) -> bool:
        return student_id in self.students

    def iter_student_reports(self):
        for student_id in self.students:
            yield self.student_report(student_id)

    def student_reports(self) -> list[dict]:
        return list(self.iter_student_reports())

    def _get_state(self):
        return deepcopy((
            self.students,
            self.laboratories,
            self.submissions
        ))

    def _restore_state(self, state) -> None:
        self.students, self.laboratories, self.submissions = deepcopy(state)

    def create_snapshot(self) -> None:
        self._snapshot = self._get_state()

    def restore_snapshot(self) -> None:
        if self._snapshot is None:
            raise ValidationError("Снимок не создан")

        self._restore_state(self._snapshot)

    @contextmanager
    def transaction(self):
        state = self._get_state()

        try:
            yield
        except Exception:
            self._restore_state(state)
            raise
        else:
            if state != (self.students, self.laboratories, self.submissions):
                self._undo_history.append(state)

    def undo(self) -> None:
        if not self._undo_history:
            raise ValidationError("Нет изменений для отмены")

        state = self._undo_history.pop()
        self._restore_state(state)

