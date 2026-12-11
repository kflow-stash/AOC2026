from copy import copy
instructs = open("data/day4.txt").read().split("\n")

def wild_equals(x,y):
    iy = 0
    while True:
        for ix in range(len(x)):
            if iy > len(y)-1:
                return True
            elif x[ix] == "?":
                x[ix] = y[iy]
                iy += 1
            elif y[iy] == "?" or x[ix] == y[iy]:
                iy += 1
            else:
                return False
            

def solve_(instruct:list[str], pattern=None):
    if pattern is None:
        pattern = [instruct[0]]

    while True:
        match_ = wild_equals(copy(pattern),instruct)
        if match_:
            return len(pattern)
        else:
            pattern += instruct[len(pattern)]
            if len(pattern) >= len(instruct):
                return len(pattern)
            

instruct_lengths = []
for instruct in instructs:
    instruct_lengths.append(solve_([x for x in instruct]))

    stop_here = 1

print(sum(instruct_lengths))

instruct2 = []
for instruct in instructs:
    instruct2 += instruct

print(solve_(instruct2))
