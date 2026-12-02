from itertools import cycle
from collections import Counter

pattern_ = "roygbv"
repeater = cycle(pattern_)

instruction_ = open("data/day2.txt").read()


# PART 1
loc = -1
for x in instruction_:
    while next(repeater) != x:
        loc += 1
    loc += 1

print(loc)

counter_ = Counter(instruction_)

reverse_pattern = ["r"] + list(reversed(pattern_))[:-1]

step_count = 0
last = "r"
for k in reverse_pattern:
    if k in counter_:
        ix = reverse_pattern.index(last)
        iy = reverse_pattern.index(k)
        add_ = 6 - (iy - ix)
        last = k

        step_count += ((counter_[k] - 1) * 6) + add_


print(step_count)
