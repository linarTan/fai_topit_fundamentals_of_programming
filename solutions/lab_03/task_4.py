def arithmetic_mean(values: list[float]) -> float:
    """Возвращает среднее; для пустого списка возвращает 0.0."""
    if not values:
        return 0.0

    total = 0.0
    count = 0
    for value in values:
        total += value
        count += 1

    return total / count


def normalize_name(name: str) -> str:
    """Убирает лишние пробелы и нормализует регистр частей имени."""
    if not name.strip():
        return ""

    return " ".join(part.capitalize() for part in name.split())


def build_report(
    student: str,
    results: list[int],
    *,
    precision: int = 2,
    prefix: str = "Результат",
) -> str:
    """Формирует отчёт; для пустого списка сообщает об отсутствии результатов."""
    student = normalize_name(student)

    if not results:
        return f"{prefix}: {student} — нет результатов"

    mean = arithmetic_mean(results)
    return f"{prefix}: {student} — {mean:.{precision}f}"

def collect_tags(*tags: str, lowercase: bool = True) -> tuple[str, ...]:
    """Возвращает очищенные теги без пустых значений и повторов."""
    result = []
    seen = set()

    for tag in tags:
        tag = tag.strip()

        if lowercase:
            tag = tag.lower()

        if tag and tag not in seen:
            result.append(tag)
            seen.add(tag)

    return tuple(result)

assert arithmetic_mean([2.0, 4.0]) == 3.0
assert arithmetic_mean([5.0]) == 5.0
assert arithmetic_mean([]) == 0.0

assert normalize_name("  аННА   иВАНОВА ") == "Анна Иванова"
assert normalize_name("БОРИС") == "Борис"
assert normalize_name("   ") == ""

assert build_report("анна", [80, 90]) == "Результат: Анна — 85.00"
assert build_report(
    "борис", [70, 81], precision=1, prefix="Среднее"
) == "Среднее: Борис — 75.5"
assert build_report("дарья", []) == "Результат: Дарья — нет результатов"

assert collect_tags(" Python ", "python", "") == ("python",)
assert collect_tags("AI", "ai", lowercase=False) == ("AI", "ai")
assert collect_tags() == ()

values = [60, 80, 100]
before = values.copy()
build_report("анна", values)
assert values == before

print(arithmetic_mean(values))
print(arithmetic_mean(values=[10.0, 20.0]))
print(normalize_name(name="  анна   иванова "))
print(build_report("анна", values, precision=1))

tags = [" Python ", "Algorithms", "python"]
print(collect_tags(*tags))

settings = {"precision": 1, "prefix": "Средний балл"}
print(build_report("борис", values, **settings))

course = "Основы программирования"


def outer():
    course = "Внешняя область"

    def inner():
        nonlocal course
        course = "Изменённая внешняя область"
        print("Внутри inner:", course)

    inner()
    print("Внутри outer:", course)
    return course

global_course = course
assert outer() == "Изменённая внешняя область"
assert course == global_course
print("Глобальная область:", course)

def add_result_wrong(value, results=[]):
    results.append(value)
    return results

first = add_result_wrong(5)
print("Первый вызов:", first)

second = add_result_wrong(4)
print("Второй вызов:", second)
print("Общий список:", first is second)


def add_result(value, results=None):
    if results is None:
        results = []

    results.append(value)
    return results


first = add_result(5)
second = add_result(4)

assert first == [5]
assert second == [4]
assert first is not second

print("После исправления:", first, second)


def apply_to_results(operation, values):
    """Применяет функцию к каждому элементу, возвращает новый список."""
    return [operation(value) for value in values]


def increase(value):
    return value + 5


values = [60, 70, 80]
print(apply_to_results(increase, values))
print(apply_to_results(lambda value: value * 2, values))
assert values == [60, 70, 80]


def make_threshold_checker(threshold):
    """Возвращает функцию, проверяющую достижение заданного порога."""
    def checker(value):
        return value >= threshold

    return checker


check_60 = make_threshold_checker(60)
check_90 = make_threshold_checker(90)

assert check_60(75) is True
assert check_90(75) is False
assert check_60(59) is False
assert check_90(90) is True

print("75 достигает порога 60:", check_60(75))
print("75 достигает порога 90:", check_90(75))