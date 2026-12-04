import common.helpers as ch
from collections import defaultdict, deque


file_path = ch.input_path(__file__)
with open(file_path, "r") as file:
    sequence = file.read().strip()

loop = "roygbv"
state = { letter : i for i,letter in enumerate(loop)}

def first():
    
    n = len(loop)
    total = 0
    curr = 0
    for val in sequence:
        total += state[val] - curr
        if state[val] <= curr:
            total += n

    print(f"result to part1 {total}" )

def second():
    i = 7
    loop2 = "rvbgyo"
    priorities = {letter : (i := i - 1) for letter in loop2}
    seq = [i for i in sequence]
    seq.sort(key = lambda x : -priorities[x])

    curr = 0
    total = 0
    n = len(loop2)
    for val in seq:
        total += state[val] - curr
        if state[val] <= curr:
            total += (state[val] - curr)  + n
        curr = state[val]

    print(f"result to part2 {total}" )



if __name__ == "__main__":
    first()
    second()
