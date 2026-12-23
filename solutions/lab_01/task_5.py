"""
Программа-информационная карточка вычислительного эксперимента.
Запрашивает у пользователя параметры эксперимента, выполняет вычисления
и выводит аккуратно оформленную карточку с результатами.
"""

name = input('Введите имя исследователя: ')
exp_name = input('Введите название эксперимента: ')
count = int(input('Введите количество выполненных запусков: '))
time = float(input('Введите длительность одного запуска в секундах: '))
real, imag = float(input('Введите действительную часть комплексного коэффициента: ')), float(input('Введите мнимую часть комплексного коэффициента: '))

time_sec = count*time
time_min = time_sec / 60
complex_ = complex(real, imag)
sq_complex = real ** 2 + imag ** 2
has_runs = bool(count)

print('========================================')
print('ЭКСПЕРИМЕНТ:', exp_name)
print('Исследователь:', name)
print('Запуски:', count)
print(f'Общее время: {time_sec:.2f} с ({time_min:.2f} мин)')
print(f'Коэффициент: {complex_}')
print(f'Квадрат модуля: {sq_complex:.2f}')
print(f'Есть выполненные запуски: {has_runs}')
print('========================================')

print()
print('Типы введённых значений:')
print(f'  name:      {type(name).__name__}')
print(f'  exp_name:  {type(exp_name).__name__}')
print(f'  count:     {type(count).__name__}')
print(f'  time:      {type(time).__name__}')
print(f'  real:      {type(real).__name__}')
print(f'  imag:      {type(imag).__name__}')
