class StepRangeIterator:
    def __init__(self, start, stop, step):
        self.value = start - step
        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.step > 0:
            if self.value + self.step < self.stop:
                self.value = self.value + self.step
                return self.value
            else:
                raise StopIteration
        else:
            if self.value + self.step > self.stop:
                self.value = self.value + self.step
                return self.value
            else:
                raise StopIteration

class StepRange:
    def __init__(self, start, stop, step):
        if step == 0:
            raise ValueError("Step cannot be zero")
        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return StepRangeIterator(self.start, self.stop, self.step)

    def __repr__(self):
        return f"{self.__class__} StepRange({self.start}, {self.stop}, {self.step})"

    def __len__(self):
        return len(list(self.__iter__()))

    def __contains__(self, item):
        if self.step > 0:
            if item < self.start or item >= self.stop:
                return False
            else:
                if item % self.step == self.start % self.step:
                    return True
                else:
                    return False
        else:
            if item > self.start or item <= self.stop:
                return False
            if item % self.step == self.start % self.step:
                return True
            else:
                return False





print(list(StepRange(0, 5, 1)))
print(list(StepRange(5, 0, -1)))
print(list(StepRange(0, 0, 1)))
print(list(StepRange(0, 5, -1)))

numbers = StepRange(3, 0, -1)
it_1 = iter(numbers)
it_2 = iter(numbers)

for i in numbers:
    print(next(it_1))
    print(next(it_2))
print(numbers)
print(len(numbers))
print(2 in numbers)
print(3 in numbers)
print(0 in numbers)