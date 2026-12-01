from collections import Counter
from functools import reduce
import operator

FILENAME = "d1/input.txt"

def prod(iterable): 
    return reduce(operator.mul, iterable, 1)


def first_and_second():
    nums = []
    with open(FILENAME, "r", encoding="UTF-8") as file:
        nums = [int(num.strip()) for num in file.readlines()]

    freqs = Counter(nums)
    largest = sorted(freqs, key=lambda x: -freqs[x])
    
    result = prod(largest[:3])
    result_second = prod(largest[-3:])
    print(f"Answer to part1 {result}\nAnswer to part2 {result_second}")


if __name__ == "__main__":
    first_and_second()
