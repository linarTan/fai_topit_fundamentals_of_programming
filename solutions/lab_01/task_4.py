student = "Анна Смирнова"
course = "Основы программирования на Python"
completed = 7
total = 10
name = student[:4]
surname = student[5:]
print(f'Первый символ имени: {name[0]}; последний символ имени: {name[-1]}')
print(student.lower())
print(student.upper())
print(f'{name[0]}.{surname[0]}.')
print(course[::-1])
print(student, " - ", course,': ',completed, '/', total, ' ', '(',completed / total * 100 ,'%)' ,sep='')
print("{} - {}: {}/{} ({}%)".format(student, course, completed, total, completed / total * 100))
print(f'{student} - {course}: {completed}/{total} ({completed / total * 100}%)')

symbol = "Я"
# symbol[0] = 'y'
print(symbol, ord(symbol), chr(ord(symbol)), symbol.encode("utf-8"), len(symbol.encode("utf-8")))
