from abc import ABC, abstractmethod
from collections.abc import Callable, Iterable, Iterator
from datetime import datetime

from task_04 import Student, Submission


class CourseEvent(ABC):
    """Общее представление события учебного курса."""

    def __init__(self) -> None:
        self.created_at = datetime.now()

    @property
    @abstractmethod
    def student_id(self) -> str:
        """Возвращает идентификатор студента."""
        pass

    @abstractmethod
    def describe(self) -> str:
        """Возвращает описание события."""
        pass


class SubmissionEvent(CourseEvent):
    """Событие сдачи лабораторной работы."""

    def __init__(self, submission: Submission) -> None:
        super().__init__()
        self.submission = submission

    @property
    def student_id(self) -> str:
        """Возвращает идентификатор студента."""
        return self.submission.student_id

    def describe(self) -> str:
        """Возвращает описание сдачи."""
        return (
            f"{self.student_id}: сдача {self.submission.laboratory_id}, "
            f"попытка {self.submission.attempt}, "
            f"балл {self.submission.score}"
        )


class AttendanceEvent(CourseEvent):
    """Событие посещения занятия."""

    def __init__(self, student_id: str, lesson: str) -> None:
        super().__init__()
        self._student_id = student_id
        self.lesson = lesson

    @property
    def student_id(self) -> str:
        """Возвращает идентификатор студента."""
        return self._student_id

    def describe(self) -> str:
        """Возвращает описание посещения."""
        return f"{self.student_id}: посещение занятия «{self.lesson}»"


class CommentEvent(CourseEvent):
    """Событие текстовой обратной связи."""

    def __init__(self, student_id: str, text: str) -> None:
        super().__init__()
        self._student_id = student_id
        self.text = text

    @property
    def student_id(self) -> str:
        """Возвращает идентификатор студента."""
        return self._student_id

    def describe(self) -> str:
        """Возвращает текст обратной связи."""
        return f"{self.student_id}: комментарий «{self.text}»"


class CourseJournal:
    """Хранит события в порядке добавления."""

    def __init__(self) -> None:
        self.__events: list[CourseEvent] = []

    def add_event(self, event: CourseEvent) -> None:
        """Добавляет событие в журнал."""
        self.__events.append(event)

    def __len__(self) -> int:
        """Возвращает количество событий."""
        return len(self.__events)

    def __iter__(self) -> Iterator[CourseEvent]:
        """Возвращает итератор по событиям."""
        return iter(self.__events)

    def __getitem__(
        self, index: int | slice
    ) -> CourseEvent | list[CourseEvent]:
        """Возвращает событие по индексу или новый список по срезу."""
        return self.__events[index]

    def __str__(self) -> str:
        """Возвращает человекочитаемое описание журнала."""
        return f"Журнал курса: {len(self)} событий"

    def __repr__(self) -> str:
        """Возвращает отладочное описание журнала."""
        descriptions = []
        for event in self.__events:
            descriptions.append(event.describe())
        return f"CourseJournal(events={descriptions!r})"

    def events_for_student(
        self, student_id: str
    ) -> Iterator[CourseEvent]:
        """Выдаёт события указанного студента."""
        for event in self.__events:
            if event.student_id == student_id:
                yield event

    def events_by_type(
        self, event_type: type[CourseEvent]
    ) -> Iterator[CourseEvent]:
        """Выдаёт события указанного типа."""
        for event in self.__events:
            if isinstance(event, event_type):
                yield event

    def summary(self) -> dict:
        """Возвращает количество событий всего и по типам."""
        counts = {}
        for event in self.__events:
            name = type(event).__name__
            counts[name] = counts.get(name, 0) + 1

        return {
            "total": len(self),
            "by_type": counts,
        }


def render_timeline(events: Iterable[CourseEvent]) -> str:
    """Формирует временную шкалу через общий метод describe()."""
    lines = []
    for event in events:
        time = event.created_at.strftime("%d.%m.%Y %H:%M:%S")
        lines.append(f"{time} — {event.describe()}")
    return "\n".join(lines)


class ScoreView:
    """Лениво предоставляет баллы сдач с возможностью повторного обхода."""

    def __init__(self, journal: CourseJournal) -> None:
        self.journal = journal

    def __iter__(self) -> Iterator[float]:
        """Выдаёт баллы событий сдачи."""
        for event in self.journal:
            if isinstance(event, SubmissionEvent):
                yield event.submission.score


class DeadlineEvent(CourseEvent):
    """Событие со сроком сдачи лабораторной работы."""

    def __init__(
        self,
        student_id: str,
        laboratory_id: str,
        deadline: datetime,
    ) -> None:
        super().__init__()
        self._student_id = student_id
        self.laboratory_id = laboratory_id
        self.deadline = deadline

    @property
    def student_id(self) -> str:
        """Возвращает идентификатор студента."""
        return self._student_id

    def describe(self) -> str:
        """Возвращает описание срока сдачи."""
        date = self.deadline.strftime("%d.%m.%Y %H:%M")
        return (
            f"{self.student_id}: срок сдачи "
            f"{self.laboratory_id} — {date}"
        )


class FilteredJournalView:
    """Лениво предоставляет события, подходящие под условие."""

    def __init__(
        self,
        journal: CourseJournal,
        predicate: Callable[[CourseEvent], bool],
    ) -> None:
        self.journal = journal
        self.predicate = predicate

    def __iter__(self) -> Iterator[CourseEvent]:
        """Выдаёт подходящие события при каждом новом обходе."""
        for event in self.journal:
            if self.predicate(event):
                yield event


def is_submission(event: CourseEvent) -> bool:
    """Проверяет, является ли событие сдачей."""
    return isinstance(event, SubmissionEvent)


if __name__ == "__main__":
    anna = Student.from_full_name("001", "Анна Иванова")
    boris = Student.from_full_name("002", "Борис Петров")
    daria = Student.from_full_name("003", "Дарья Смирнова")

    anna.add_submission("lab_01", 1, 70.0)
    anna.add_submission("lab_01", 2, 95.0)
    boris.add_submission("lab_01", 1, 85.0)
    daria.add_submission("lab_02", 1, 90.0)

    journal = CourseJournal()

    journal.add_event(AttendanceEvent(anna.student_id, "Итераторы"))
    journal.add_event(AttendanceEvent(boris.student_id, "Итераторы"))
    journal.add_event(AttendanceEvent(daria.student_id, "Итераторы"))

    journal.add_event(SubmissionEvent(anna.submissions[0]))
    journal.add_event(CommentEvent(anna.student_id, "Исправить ошибки"))
    journal.add_event(SubmissionEvent(anna.submissions[1]))

    journal.add_event(SubmissionEvent(boris.submissions[0]))
    journal.add_event(CommentEvent(boris.student_id, "Работа принята"))

    journal.add_event(SubmissionEvent(daria.submissions[0]))
    journal.add_event(CommentEvent(daria.student_id, "Хорошая работа"))

    print(journal)
    print(repr(journal))
    print("Количество событий:", len(journal))

    print("\nОбход журнала:")
    for event in journal:
        print(event.describe())

    print("\nПервое событие:")
    print(journal[0].describe())

    print("\nСрез журнала:")
    print(render_timeline(journal[1:4]))

    print("\nСобытия Анны:")
    print(render_timeline(journal.events_for_student(anna.student_id)))

    print("\nСобытия сдачи:")
    print(render_timeline(journal.events_by_type(SubmissionEvent)))

    print("\nВременная шкала:")
    print(render_timeline(journal))

    print("\nСводка:")
    print(journal.summary())

    scores = ScoreView(journal)

    print("\nБаллы:", list(scores))
    print("Повторный обход:", list(scores))

    total = 0.0
    count = 0
    for score in scores:
        total += score
        count += 1

    if count:
        print("Средний балл:", total / count)
        print("Лучший балл:", max(scores))

    journal.add_event(
        DeadlineEvent(
            anna.student_id,
            "lab_03",
            datetime(2026, 12, 20, 23, 59),
        )
    )

    print("\nШкала после добавления DeadlineEvent:")
    print(render_timeline(journal))

    submission_view = FilteredJournalView(journal, is_submission)

    print("\nФильтрация через именованную функцию:")
    print(render_timeline(submission_view))

    print("\nПовторный обход представления:")
    print(render_timeline(submission_view))

    anna_view = FilteredJournalView(
        journal,
        lambda event: event.student_id == anna.student_id,
    )

    print("\nФильтрация через lambda:")
    print(render_timeline(anna_view))

    print("\nПовторный обход представления:")
    print(render_timeline(anna_view))