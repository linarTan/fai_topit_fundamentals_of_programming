def mean(values):
    """Принимает числа. Возвращает среднее или None для пустой коллекции."""
    if not values:
        return None

    total = 0
    for value in values:
        total += value

    return total / len(values)


def minimum(values):
    """Принимает числа. Возвращает минимум или None для пустой коллекции."""
    if not values:
        return None

    result = values[0]
    for i in range(1, len(values)):
        if values[i] < result:
            result = values[i]

    return result


def maximum(values):
    """Принимает числа. Возвращает максимум или None для пустой коллекции."""
    if not values:
        return None

    result = values[0]
    for i in range(1, len(values)):
        if values[i] > result:
            result = values[i]

    return result


def classify(score):
    """Принимает балл 0–100 или None. Возвращает категорию."""
    if score is None:
        return "нет результатов"
    if score >= 90:
        return "отличный"
    if score >= 75:
        return "хороший"
    if score >= 60:
        return "удовлетворительный"

    return "недостаточный"


def student_summary(name, results):
    """Принимает имя и оценки 0–100. Возвращает статистику студента."""
    average = mean(results)

    return {
        "name": name,
        "count": len(results),
        "mean": average,
        "minimum": minimum(results),
        "maximum": maximum(results),
        "category": classify(average),
    }


def find_top_students(students):
    """Возвращает имена всех лидеров. Студентов без оценок пропускает."""
    top_students = []
    best_mean = None

    for name, results in students.items():
        average = mean(results)

        if average is None:
            continue

        if best_mean is None or average > best_mean:
            best_mean = average
            top_students = [name]
        elif average == best_mean:
            top_students.append(name)

    return top_students


def group_summary(students):
    """Принимает словарь студентов. Возвращает статистику и рейтинг."""
    categories = {
        "отличный": 0,
        "хороший": 0,
        "удовлетворительный": 0,
        "недостаточный": 0,
        "нет результатов": 0,
    }

    student_data = []
    total = 0
    count = 0

    for name, results in students.items():
        data = student_summary(name, results)
        student_data.append(data)
        categories[data["category"]] += 1

        for value in results:
            total += value
            count += 1

    rating = [
        data for data in student_data
        if data["mean"] is not None
    ]
    rating = sorted(
        rating,
        key=lambda data: data["mean"],
        reverse=True,
    )

    return {
        "count": len(students),
        "mean": total / count if count else None,
        "categories": categories,
        "leaders": find_top_students(students),
        "rating": rating,
    }


def format_report(student_data, group_data):
    """Принимает готовую статистику. Возвращает текст отчёта."""
    lines = []

    for data in student_data:
        if data["mean"] is None:
            lines.append(f'{data["name"]}: нет результатов')
        else:
            lines.append(
                f'{data["name"]}: '
                f'среднее {data["mean"]:.2f}, '
                f'минимум {data["minimum"]}, '
                f'максимум {data["maximum"]}, '
                f'категория — {data["category"]}'
            )

    if group_data["mean"] is None:
        lines.append("Среднее группы: нет результатов")
    else:
        lines.append(f'Среднее группы: {group_data["mean"]:.2f}')

    leaders = ", ".join(group_data["leaders"]) or "нет"
    lines.append(f"Лидеры: {leaders}")

    for category, count in group_data["categories"].items():
        lines.append(f"{category}: {count}")

    lines.append("Рейтинг:")
    for place, data in enumerate(group_data["rating"], start=1):
        lines.append(
            f'{place}. {data["name"]} — {data["mean"]:.2f}'
        )

    return "\n".join(lines)


students = {
    "Анна": [78, 91, 84, 88],
    "Борис": [60, 72, 68],
    "Дарья": [95, 93, 97, 90],
    "Илья": [55, 61],
}

before = {name: results.copy() for name, results in students.items()}

student_data = [
    student_summary(name, results)
    for name, results in students.items()
]
group_data = group_summary(students)

assert find_top_students(students) == ["Дарья"]
assert student_summary("Анна", students["Анна"])["minimum"] == 78
assert student_summary("Анна", students["Анна"])["maximum"] == 91
assert group_data["mean"] == 1032 / 13
assert students == before

single = {"Анна": [80]}
assert find_top_students(single) == ["Анна"]
assert group_summary(single)["mean"] == 80

leaders = {"Анна": [80, 100], "Борис": [90], "Илья": [70]}
assert find_top_students(leaders) == ["Анна", "Борис"]

assert group_summary({})["mean"] is None
assert group_summary({})["rating"] == []
assert find_top_students({}) == []

empty_results = {"Анна": [], "Борис": [80]}
assert student_summary("Анна", [])["category"] == "нет результатов"
assert group_summary(empty_results)["mean"] == 80
assert find_top_students(empty_results) == ["Борис"]
assert group_summary({"Анна": []})["mean"] is None

for score, expected in [
    (0, "недостаточный"),
    (59, "недостаточный"),
    (60, "удовлетворительный"),
    (74, "удовлетворительный"),
    (75, "хороший"),
    (89, "хороший"),
    (90, "отличный"),
    (100, "отличный"),
]:
    assert classify(score) == expected

assert minimum([]) is None
assert maximum([]) is None
assert mean([]) is None
assert isinstance(format_report([], group_summary({})), str)

print(format_report(student_data, group_data))