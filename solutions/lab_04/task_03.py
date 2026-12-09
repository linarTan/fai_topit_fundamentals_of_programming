import tracemalloc

def read_measurements(lines):
    """Преобразует непустые строки в вещественные числа."""
    for num in lines:
        if num:
            yield float(num)

def filter_range(values, minimum: float, maximum: float):
    """Пропускает только значения из закрытого диапазона."""
    for value in values:
        if float(value) >= minimum and float(value) <= maximum:
            yield float(value)

def moving_average(values, window_size: int):
    """Выдает скользящее среднее для заданного размера окна."""
    if window_size <= 0:
        raise ValueError('window_size must be positive')
    window = []
    for i in values:
        if len(window) < window_size:
            window.append(i)
        else:
            window.pop(0)
            window.append(i)
        if len(window) == window_size:
            yield sum(window) / window_size

def take(n, iterable):
    """Возвращает первые n значеией iterable."""
    if n == 0:
        return
    taken_count = 0
    for i in iterable:
        if taken_count < n:
            taken_count += 1
            yield i
            if taken_count == n:
                break
        else:
            break

def drop(n, iterable):
    """Пропускает первые n значений iterable и возращает оставшиеся."""
    dropped_count = 0
    for i in iterable:
        if dropped_count < n:
            dropped_count += 1
        else:
            yield i

def batch(iterable, size):
    """Обхединяет в покеты по размеру size."""
    batch = []
    for i in iterable:
        batch.append(i)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch

if __name__ == "__main__":

    raw_lines = ["10.0", "", "12.5", "100.0", "11.5", "13.0", "9.5"]

    numbers = read_measurements(raw_lines)
    filtered = filter_range(numbers, 10, 20)
    window = moving_average(filtered, 2)

    print(next(window))
    print(next(window))
    other_nums = list(window)
    print(other_nums)

    numbers = read_measurements(raw_lines)
    filtered = filter_range(numbers, 10, 20)
    window = moving_average(filtered, 2)

    print(next(window))
    print(next(window))
    other_nums = list(window)
    print(other_nums)

    other_nums = list(window)
    print(other_nums)

    squares = [number ** 2 for number in range(1, 21) if number % 2 == 0]
    print(squares)

    strs = ["10.0", "", "12.5", "100.0", "11.5", "13.0", "9.5", ]
    lens = {len(st) for st in strs if st}
    print(lens)

    squars_dict = {num: num**2 for num in range (1, 11)}
    print(squars_dict)

    swuares_sum = sum(num**2 for num in range (1, 2000))
    print(swuares_sum)

    raw_lines = [
        "10.0", "", "12.0", "100.0", "14.0",
        "16.0", "", "18.0", "20.0", "3.0",
        "22.0", "24.0", "", "26.0", "28.0",
        "30.0", "200.0",
    ]

    numbers = read_measurements(raw_lines)
    filtered = filter_range(numbers, 10, 30)
    window = moving_average(filtered, 2)
    drop_ = drop(1, window)
    take_ = take(7, drop_)
    batch_ = batch(take_, 3)
    print(next(batch_))
    print(next(batch_))
    print(next(batch_))

    # Общие входные данные для двух вариантов
    raw_lines = [str(num) for num in range(100_000)]

    tracemalloc.start()

    numbers = read_measurements(raw_lines)
    filtered = filter_range(numbers, 0, 100_000)
    window = moving_average(filtered, 2)

    for value in window:
        pass

    _, peak_generator = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tracemalloc.start()

    numbers = list(read_measurements(raw_lines))
    filtered = list(filter_range(numbers, 0, 100_000))
    window = list(moving_average(filtered, 2))

    _, peak_list = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"Пиковая память генераторов: {peak_generator / 1024:.2f} Кбайт")
    print(f"Пиковая память списков: {peak_list / 1024:.2f} Кбайт")
