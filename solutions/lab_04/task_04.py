from dataclasses import dataclass
from collections.abc import Iterator

@dataclass
class Submission:
    """Хранит данные одной попытки сдачи лабораторной работы."""
    student_id: str
    laboratory_id: str
    attempt: int
    score: float
    comment: str = ""

    def __post_init__(self) -> None:
        if not self.student_id:
            raise ValueError("Student ID is required")
        if not self.laboratory_id:
            raise ValueError("Laboratory ID is required")
        if self.attempt < 1:
            raise ValueError("Attempt must be greater than 0")
        if self.score < 0 or self.score > 100:
            raise ValueError("Score must be between 0 and 100")

class Student:

    def __init__(self, student_name: str, student_id: str)->None:
        if not self.is_valid_id(student_id):
            raise ValueError("Student ID must be a non-empty string")

        self.student_id = student_id
        self.student_name = student_name
        self.__submission = []

    def add_submission(self, laboratory_id: str, attempt: int, score: float)->None:
        self.__submission.append(Submission(self.student_id, laboratory_id, attempt, score))

    @property
    def submissions(self) -> tuple[Submission, ...]:
        """Возвращает сдачи без доступа к изменению внутреннего списка."""
        return tuple(self.__submission)

    @property
    def average_score(self)-> float:
        """Возвращает средний балл по всем попыткам или 0.0, если сдач нет."""
        av_score = 0
        for i in self.__submission:
            av_score += i.score
        if self.__submission:
            return av_score / len(self.__submission)
        else:
            return 0.0

    def best_score(self, laboratory_id: str) -> float | None:
        """Возвращает лучший балл за указанную работу или None, если сдач нет."""
        best = None
        for submission in self.__submission:
            if submission.laboratory_id == laboratory_id:
                if best is None or submission.score > best:
                    best = submission.score
        return best

    def __len__(self) -> int:
        """Возвращает количество попыток сдачи."""
        return len(self.__submission)

    def __iter__(self) -> Iterator[Submission]:
        """Возвращает итератор по работам студента."""
        return iter(self.__submission)

    def __str__(self) -> str:
        """Возвращает человекочитаемое представление студента."""
        return (
            f"Студент {self.student_name}, ID: {self.student_id}, "
            f"попыток сдачи: {len(self)}"
        )

    def __repr__(self) -> str:
        """Возвращает отладочное представление студента."""
        return (
            f"Student(student_name={self.student_name!r}, "
            f"student_id={self.student_id!r}, "
            f"submissions={self.__submission!r})"
        )

    @classmethod
    def from_full_name(cls, student_id: str, full_name: str) -> "Student":
        """Создаёт студента по идентификатору и полному имени."""
        student_name = " ".join(full_name.split())
        return cls(student_name=student_name, student_id=student_id)

    @staticmethod
    def is_valid_id(student_id: str) -> bool:
        """Проверяет, что идентификатор — непустая строка."""
        return isinstance(student_id, str) and bool(student_id.strip())

    def sorted_by_attempt(self) -> list[Submission]:
        """Возвращает работы по возрастанию номера попытки."""
        return sorted(
            self.__submission,
            key=lambda submission: submission.attempt,
        )

    def sorted_by_score(self) -> list[Submission]:
        """Возвращает работы по возрастанию балла."""
        return sorted(
            self.__submission,
            key=lambda submission: submission.score,
        )

class Course:
    """Хранит студентов и управляет сдачами лабораторных работ."""

    def __init__(self) -> None:
        self.__students: dict[str, Student] = {}

    def add_student(self, student: Student) -> None:
        """Регистрирует студента с уникальным идентификатором."""
        if student.student_id in self.__students:
            raise ValueError("Student is already registered")
        self.__students[student.student_id] = student

    def get_student(self, student_id: str) -> Student:
        """Возвращает студента по идентификатору."""
        return self.__students[student_id]

    def submit(
        self,
        student_id: str,
        laboratory_id: str,
        attempt: int,
        score: float,
    ) -> None:
        """Добавляет попытку сдачи зарегистрированному студенту."""
        student = self.get_student(student_id)
        student.add_submission(laboratory_id, attempt, score)

    def top_students(self, limit: int = 3) -> list[Student]:
        """Возвращает студентов с наибольшим средним баллом."""
        if limit < 0:
            raise ValueError("Limit must not be negative")
        return sorted(
            self.__students.values(),
            key=lambda student: student.average_score,
            reverse=True,
        )[:limit]

    def __contains__(self, student_id: str) -> bool:
        """Проверяет наличие студента по идентификатору."""
        return student_id in self.__students

    def __len__(self) -> int:
        """Возвращает количество зарегистрированных студентов."""
        return len(self.__students)

    def __iter__(self) -> Iterator[Student]:
        """Возвращает итератор по студентам."""
        return iter(self.__students.values())

if __name__ == "__main__":
    student = Student.from_full_name("001", "Анна Иванова")
    course = Course()
    course.add_student(student)

    course.submit("001", "lab_01", 1, 80.0)
    course.submit("001", "lab_01", 2, 95.0)

    print(len(student))
    print(len(course))

    works = iter(student)
    print(next(works).score)
    print(next(works).score)

    students = iter(course)
    print(next(students).student_name)

    print("001" in course)
    print("002" in course)



