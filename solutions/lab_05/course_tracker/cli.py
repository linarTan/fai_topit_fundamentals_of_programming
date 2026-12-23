import shlex
from .utils import log_command, memory_info, memory_profile
import tracemalloc
from .services import Course
from .models import Student, Laboratory
from .exceptions import CourseTrackerError
from .storage import (
    save_course,
    load_course,
    import_students,
    import_submissions,
    export_json,
    export_csv
)
from datetime import date

@log_command
def execute_command(course: Course, args: list[str], path: str) -> None:
    match args:
        case ["help"]:
            print("""
student add ID "Имя" Группа
student list [full_name/group/student_id]
student show ID
student activate ID
student deactivate ID
student search Запрос

lab add ID "Название" Балл Дата Теги
lab list
lab show ID
lab search Запрос

submit ID LAB_ID Балл "Комментарий"
submission accept ID LAB_ID Попытка
submission reject ID LAB_ID Попытка "Причина"
history ID

memory
memory profile

report student ID
report group
report lab LAB_ID
report missing
top Количество

import students Путь
import submissions Путь
export json Путь
export csv Путь

snapshot create
snapshot restore
undo
save
exit
""")

        case ["student", "add", student_id, name, group]:
            with course.transaction():
                course.add_student(Student(student_id, name, group))
            print("Студент добавлен")

        case ["student", "list"]:
            for student in course.list_students():
                print(student)

        case ["student", "list", sort_by]:
            for student in course.list_students(sort_by):
                print(student)

        case ["student", "show", student_id]:
            print(course.get_student(student_id))

        case ["student", "activate", student_id]:
            with course.transaction():
                course.activate_student(student_id)
            print("Студент активирован")

        case ["student", "deactivate", student_id]:
            with course.transaction():
                course.deactivate_student(student_id)
            print("Студент деактивирован")

        case ["student", "search", query]:
            for student in course.search_students(query):
                print(student)

        case ["lab", "add", lab_id, title, score, deadline, tags]:
            with course.transaction():
                course.add_laboratory(
                    Laboratory(
                        lab_id,
                        title,
                        "",
                        float(score),
                        date.fromisoformat(deadline),
                        set(tags.split(","))
                    )
                )
            print("Лабораторная работа добавлена")

        case ["lab", "list"]:
            for laboratory in course.list_laboratories():
                print(laboratory)

        case ["lab", "show", lab_id]:
            print(course.get_laboratory(lab_id))

        case ["lab", "search", query]:
            for laboratory in course.search_laboratories(query):
                print(laboratory)

        case ["submit", student_id, lab_id, score, *comment]:
            with course.transaction():
                submission = course.submit(
                    student_id, lab_id, float(score), " ".join(comment)
                )
            print(f"Сохранена попытка № {submission.attempt}")

        case ["submission", "accept", student_id, lab_id, attempt]:
            with course.transaction():
                course.accept_submission(student_id, lab_id, int(attempt))
            print("Попытка принята")

        case ["submission", "reject", student_id, lab_id, attempt, comment]:
            with course.transaction():
                course.reject_submission(
                    student_id, lab_id, int(attempt), comment
                )
            print("Попытка отклонена")

        case ["history", student_id]:
            for submission in course.history(student_id):
                print(submission)
        case ["report", "student", student_id]:
            print(course.student_report(student_id))

        case ["report", "group"]:
            print(course.group_report())

        case ["report", "lab", lab_id]:
            print(course.laboratory_report(lab_id))

        case ["report", "missing"]:
            print(course.missing_report())

        case ["top", limit]:
            for student in course.top_students(int(limit)):
                print(student.full_name, course.average_score(student.student_id))

        case ["snapshot", "create"]:
            course.create_snapshot()
            print("Снимок создан")

        case ["snapshot", "restore"]:
            with course.transaction():
                course.restore_snapshot()
            print("Снимок восстановлен")

        case ["undo"]:
            course.undo()
            print("Последнее изменение отменено")

        case ["save"]:
            save_course(course, path)
            print("Данные сохранены")
        case ["import", "students", file_path]:
            with course.transaction():
                result = import_students(course, file_path)
            print(result)

        case ["import", "submissions", file_path]:
            with course.transaction():
                result = import_submissions(course, file_path)
            print(result)

        case ["export", "json", file_path]:
            export_json(course, file_path)
            print("Отчёт экспортирован в JSON")

        case ["export", "csv", file_path]:
            export_csv(course, file_path)
            print("Отчёт экспортирован в CSV")

        case ["memory"]:
            print(memory_info(course))

        case ["memory", "profile"]:
            print(memory_profile(course))

        case _:
            print("Неизвестная команда. Введите help")


def run_cli(path: str = "course.json") -> None:
    tracemalloc.start()
    course = load_course(path)

    print("CourseTracker 1.0")
    print("Введите help для просмотра команд.")

    while True:
        try:
            args = shlex.split(input("course-tracker> "))

            if not args:
                continue

            if args == ["exit"]:
                save_course(course, path)
                print("Работа завершена")
                break

            execute_command(course, args, path)

        except (CourseTrackerError, ValueError, OSError) as error:
            print(f"Ошибка: {error}")