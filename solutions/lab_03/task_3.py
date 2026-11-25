submissions = [
    ("anna", "lab_01", 5),
    ("boris", "lab_01", 4),
    ("anna", "lab_02", 5),
    ("daria", "lab_01", 3),
    ("boris", "lab_02", 5),
    ("anna", "lab_01", 4),
]

students = set()
works = set()
studs_works = {}
best_result = {}
attemps = {}
studs_works_set = {}

for sub in submissions:
    student, laboratory, result = sub
    key = (student, laboratory)

    students.add(student)
    works.add(laboratory)

    if student not in studs_works:
        studs_works[student] = []
    studs_works[student].append((laboratory, result))

    if key not in best_result:
        best_result[key] = result
    elif result > best_result[key]:
        best_result[key] = result

    if key not in attemps:
        attemps[key] = 1
    else:
        attemps[key] += 1

    if laboratory not in studs_works_set:
        studs_works_set[laboratory] = set()
    studs_works_set[laboratory].add(student)

good_studs = (
    studs_works_set.get("lab_01", set())
    & studs_works_set.get("lab_02", set())
)

print("Студенты:", students)
print("Лабораторные:", works)
print("Попытки студентов:", studs_works)
print("Лучшие результаты:", best_result)
print("Количество попыток:", attemps)
print("Сдавали обе работы:", good_studs)

new_submission = ("boris", "lab_01", 5)
submissions.append(new_submission)

student, laboratory, result = new_submission
key = (student, laboratory)

students.add(student)
works.add(laboratory)

if student not in studs_works:
    studs_works[student] = []
studs_works[student].append((laboratory, result))

if key not in best_result:
    best_result[key] = result
elif result > best_result[key]:
    best_result[key] = result

if key not in attemps:
    attemps[key] = 1
else:
    attemps[key] += 1

if laboratory not in studs_works_set:
    studs_works_set[laboratory] = set()
studs_works_set[laboratory].add(student)

good_studs = (
    studs_works_set.get("lab_01", set())
    & studs_works_set.get("lab_02", set())
)

print("\nПосле добавления записи:", new_submission)
print("Студенты:", students)
print("Лабораторные:", works)
print("Попытки студентов:", studs_works)
print("Лучшие результаты:", best_result)
print("Количество попыток:", attemps)
print("Сдавали обе работы:", good_studs)
print()

a = input('Введите команду: ').split()

if not a:
    print('Команда не введена')
else:
    match a[0]:
        case 'student' if len(a) == 2:
            print(studs_works.get(a[1], 'Нет данных'))

        case 'best' if len(a) == 3:
            print(best_result.get((a[1], a[2]), 'Нет данных'))

        case 'attempts' if len(a) == 3:
            print(attemps.get((a[1], a[2]), 'Нет данных'))

        case 'completed' if len(a) == 2:
            print(studs_works_set.get(a[1], 'Нет данных'))

        case _:
            print('Неизвестная команда или неверное число аргументов')