mark = 0
res = int(input('Введите результат ученика '))
work_type = input('Введите тип работы ')
skips = int(input('Введите количество пропусков '))

if not (0 <= res <= 100):
    print('Неправильный ввод результата')
elif not (0 <= skips <= 5):
    print('Неправильный ввод пропусков')
else:
    if res >= 90:
        mark = 5
    elif res >= 75:
        mark = 4
    elif res >= 60:
        mark = 3
    else:
        mark = 2

    if skips > 3 and mark > 2:
        mark -= 1

    match mark:
        case 5:
            level = 'отличный'
        case 4:
            level = 'хороший'
        case 3:
            level = 'удовлетворительный'
        case 2:
            level = 'недостаточный'

    match work_type:
        case 'exam':
            description = 'экзаменационная работа'
        case 'project':
            description = 'проектная работа'
        case 'practice':
            description = 'практическая работа'
        case _:
            description = 'неизвестный тип работы'

    print(f'{description}, результат: {level}')

print()

records = [
    (95, "exam", 0),
    (78, "project", 4),
    (60, "practice", 2),
    (0, "exam", 0),
    (59, "project", 5),
    (74, "practice", 3),
    (75, "exam", 0),
    (89, "project", 4),
    (90, "practice", 3),
    (100, "exam", 5),
]
marks = [[] for _ in range(4)]
studs_num = 1
for stud in records:
    stud_data = []
    res, work_type, skips = stud[0], stud[1], stud[2]
    if not(0<=res<=100):
        print('Неправильный ввод, результата')
    elif not(0<=skips<=5):
        print('Неправильный ввод, пропусков')
    else:
        if 90 <= res <= 100:
            mark = 5
        elif 75 <= res <= 89:
            mark = 4
        elif 60 <= res <= 74:
            mark = 3
        else:
            mark = 2

        skip_ind = 0
        if skips > 3:
            skip_ind = 1

        total = mark - skip_ind
        if total == 5:
            stud_data.append('результат: отличный')
            marks[3].append(1)
        elif total == 4:
            stud_data.append('результат: хороший')
            marks[2].append(1)
        elif total == 3:
            stud_data.append('результат: удовлетворительный')
            marks[1].append(1)
        else:
            stud_data.append('результат: недостаточный')
            marks[0].append(1)

        match work_type:
            case 'exam':
                stud_data.append('экзаменационная работа')
            case 'project':
                stud_data.append('проектная работа')
            case 'practice':
                stud_data.append('практическая работа')
            case _:
                stud_data.append('Неправильный ввод, типа работы')
        print(f'Студент {studs_num}: {stud_data[1]}, {stud_data[0]}')
        studs_num += 1
print()
print('Число студентов, получивших результат - Отлично:', len(marks[3]))
print('Число студентов, получивших результат - Хорошо:', len(marks[2]))
print('Число студентов, получивших результат - Удовлетворитльно:', len(marks[1]))
print('Число студентов, получивших результат - Недостаточно:', len(marks[0]))

