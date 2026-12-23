from dataclasses import dataclass, field
from datetime import date, datetime
from .exceptions import ValidationError

@dataclass
class Student:
    student_id: str
    full_name: str
    group: str
    registered_at: date = field(default_factory=date.today)
    active: bool = True

    def __post_init__(self):
        if not self.student_id:
            raise ValidationError("ID не может быть пустым")
        if " " in self.student_id:
            raise ValidationError("ID не должен содержать пробелы")
        if not self.full_name.strip():
            raise ValidationError("Имя не может быть пустым")

@dataclass
class Laboratory:
    laboratory_id: str
    title: str
    description: str
    max_score: float
    deadline: date
    tags: set[str]

    def __post_init__(self):
        if not self.laboratory_id.strip():
            raise ValidationError("ID не может быть пустым")
        if not self.title.strip():
            raise ValidationError("Название не может быть пустым")
        if self.max_score <= 0:
            raise ValidationError("Максимальный балл должен быть положительным")
        self.tags = {tag.lower().strip() for tag in self.tags}
        if "" in self.tags:
            raise ValidationError("Теги не могут быть пустыми")

@dataclass
class Submission:
    student_id: str
    laboratory_id: str
    attempt: int
    score: float
    submitted_at: datetime = field(default_factory=datetime.now)
    comment: str = ""
    status: str = "submitted"

    def __post_init__(self):
        if self.attempt <= 0:
            raise ValidationError("Номер попытки должен быть положительным")

        if self.score < 0:
            raise ValidationError("Балл не может быть отрицательным")

        if self.status not in {"submitted", "accepted", "rejected"}:
            raise ValidationError("Недопустимый статус попытки")
