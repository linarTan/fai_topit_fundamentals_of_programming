import logging
from functools import wraps
import sys
import tracemalloc


logging.basicConfig(
    filename="course_tracker.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)


def log_command(func):
    @wraps(func)
    def wrapper(course, args, path):
        logging.info("Команда: %s", " ".join(args))

        try:
            result = func(course, args, path)
        except Exception as error:
            logging.error("Ошибка: %s", error)
            raise

        logging.info("Команда обработана")
        return result

    return wrapper

def memory_info(course) -> dict:
    current, peak = tracemalloc.get_traced_memory()

    return {
        "students": len(course.students),
        "laboratories": len(course.laboratories),
        "submissions": len(course.submissions),
        "students_bytes": sys.getsizeof(course.students),
        "laboratories_bytes": sys.getsizeof(course.laboratories),
        "submissions_bytes": sys.getsizeof(course.submissions),
        "current_memory": current,
        "peak_memory": peak
    }

def memory_profile(course) -> dict:
    tracemalloc.reset_peak()
    before = tracemalloc.get_traced_memory()[0]

    reports = course.student_reports()

    list_peak = tracemalloc.get_traced_memory()[1] - before
    del reports

    tracemalloc.reset_peak()
    before = tracemalloc.get_traced_memory()[0]

    for report in course.iter_student_reports():
        pass

    generator_peak = tracemalloc.get_traced_memory()[1] - before

    return {
        "list_peak_bytes": list_peak,
        "generator_peak_bytes": generator_peak
    }