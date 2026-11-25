measurements = [12, 15, 11, 18, 18, 9, 21, 15, 7, 18]
count_meas = 0
sum_meas = 0
min_meas = 100
max_meas = 0
even_nums_counter = 0
for i in measurements:
    count_meas += 1
    sum_meas += i
    if i < min_meas:
        min_meas = i
    if i > max_meas:
        max_meas = i
    if i % 2 == 0:
        even_nums_counter += 1

mean = sum_meas / count_meas
bigger_count = 0
for i in measurements:
    if i > mean:
        bigger_count += 1
print('Сумма:', sum_meas)
print('Минимальное значение:', min_meas)
print('Максимальное значение:', max_meas)
print('Количество чётных значений:', even_nums_counter)
print('Среднее арифметическое:', mean)
print('Количество значений выше среднего:', bigger_count)
print()
assert count_meas == 10
assert sum_meas == 144
assert min_meas == 7
assert max_meas == 21
assert even_nums_counter == 4
assert mean == 14.4
assert bigger_count == 6

n = int(input('Введите число которое хотите найти '))
def lin_search(measurements, count_meas, n):
    comparation_lin = 0

    for i in range(count_meas):
        comparation_lin += 1
        if measurements[i] == n:
            return i, comparation_lin

    return -1, comparation_lin
print(lin_search(measurements, count_meas ,n))

m = int(input('Введите число которое хотите проверить на простоту '))

def is_prime(m):
    if m < 2:
        return 1

    c = 0
    i = 2

    while i * i <= m:
        if m % i == 0:
            c = 1
            break
        i += 1

    return c

assert is_prime(1) == 1
assert is_prime(2) == 0
assert is_prime(29) == 0
assert is_prime(49) == 1

c = is_prime(m)
if c == 0:
    print('Ваше число простое')
else:
    print('Ваше число не простое')


def sel_sort(measurements, count_meas):
    comparation_ins = 0

    for i in range(count_meas-1):
        min = i

        for j in range(i+1, count_meas):
            comparation_ins += 1
            if measurements[j] < measurements[min]:
                min = j
        measurements[i], measurements[min] = measurements[min], measurements[i]
    return measurements, comparation_ins
measurements, comparation_ins = sel_sort(measurements, count_meas)

assert sel_sort([3, 1, 2], 3)[0] == [1, 2, 3]
assert sel_sort([2, 2, 1], 3)[0] == [1, 2, 2]
assert sel_sort([], 0)[0] == []

print(measurements)

def bin_search(measurements, count_meas, n):
    l = 0
    r = count_meas - 1
    comparation_bin = 0

    while l <= r:
        comparation_bin += 1
        mid_index = (l + r) // 2

        if measurements[mid_index] == n:
            return mid_index, comparation_bin

        comparation_bin += 1
        if measurements[mid_index] > n:
            r = mid_index - 1
        else:
            l = mid_index + 1

    return -1, comparation_bin

print(bin_search(measurements,count_meas, n))

print('Размер | Искомое число | Линейный поиск | Бинарный поиск')
for count_meas in (10, 100, 1000):
    measurements_test = list(range(count_meas, 0, -1))

    measurements_test, comparation_ins = sel_sort(measurements_test, count_meas)

    for n in (1, count_meas // 2, count_meas, count_meas + 1):
        ind_lin, comparation_lin = lin_search(measurements_test, count_meas, n)
        ind_bin, comparation_bin = bin_search(measurements_test, count_meas, n)

        expected = n - 1 if 1 <= n <= count_meas else -1
        assert ind_lin == expected
        assert ind_bin == expected

        print(f"{count_meas} | {n} | "f"{comparation_lin} | {comparation_bin}")