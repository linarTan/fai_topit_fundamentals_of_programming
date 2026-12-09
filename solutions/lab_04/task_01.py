# values = [10, 20, 30]
# iterator = iter(values)
#
# print(iterator is values)
# print(iter(iterator) is iterator)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# # print(next(iterator))
# print()
#
# def consume(iterable) -> list:
#     """Собирает элементы iterable, вручную используя iter() и next()."""
#     it = iter(iterable)
#     ans = []
#     while True:
#         try:
#             value = next(it)
#             ans.append(value)
#         except StopIteration:
#             break
#     return ans
#
# ex_list = [10, 20, 30]
# ex_tuple = (10, 20, 30)
# ex_str = "python"
# ex_range = range(5)
# it = iter(ex_list)
# next(it)
#
# print(consume(ex_list))
# print(consume(ex_tuple))
# print(consume(ex_str))
# print(consume(ex_range))
# print(consume(it))
# print()
#
values = [10, 20, 30]
# print(consume(values))
# print(consume(values))
#
# iterator = iter(values)
#
# print(consume(iterator))
# print(consume(iterator))

def my_enumerate(iterable, start=0):
    for i in iterable:
        yield start, i
        start += 1


def my_zip(first, second):
    it_f = iter(first)
    it_s = iter(second)
    while True:
        try:
            val_f = next(it_f)
            val_s = next(it_s)
            yield val_f, val_s
        except StopIteration:
            break
print(list(iter(values)))

print(list(my_enumerate(values)))
print(list(my_zip(values, range(10))))