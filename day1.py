from collections import Counter

input_ = [int(x) for x in open("data/day1.txt").readlines()]


# PART 1
counter_ = Counter(input_)

top3 = counter_.most_common(3)

result_ = top3[0][0] * top3[1][0] * top3[2][0]

print("part 1: " + str(result_))

bottom3 = sorted(counter_.items(), key=lambda x: x[1])[:3]

result2_ = bottom3[0][0] * bottom3[1][0] * bottom3[2][0]

print("part 2: " + str(result2_))
