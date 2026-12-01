from math import prod

FNAME = "in1.txt"

# read in a list of ints from file    
data = [int(line) for line in open(FNAME).read().splitlines()]

# count how many times each int appears and sort
counts = [(data.count(i), i) for i in set(data)]
counts.sort()

# multiply the three ids with the highest counts
part1 = prod(i[1] for i in counts[-3:])
print("Part 1:", part1)

# multiply the three ids with the lowest counts
part2 = prod(i[1] for i in counts[:3])
print("Part 2:", part2)
