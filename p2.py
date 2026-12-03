FNAME = "in2.txt"
RAINBOW = 'roygbv'

data = open(FNAME).read().strip()

def distance(a, b):
    if a == b: # could solve this with math below, but special case is easier/clearer
        return len(RAINBOW)
    return (RAINBOW.index(b) - RAINBOW.index(a)) % len(RAINBOW)

# process each character in the input sequence
# adding the distance of each hop
part1 = 0
current = 'r'
for c in data:
    part1 += distance(current, c)
    current = c
print("Part 1:", part1)

# pretty sure this is O(n^2) and O(n) seems extremely achievable,
# but this was faster to code/reason
part2 = 0
current = 'r'
dmax = 0
while len(data) > 0:
    # find the greediest (farthest) next step
    dmax = 0 # max distance
    for c in data:
        d = distance(current, c)
        if d > dmax:
            dmax = d
            val = c
    part2 += dmax
    
    # remove the chosen value then move on
    i = data.index(val)
    data = data[:i] + data[i+1:]
    current = val
print("Part 2:", part2)

# O(n) (?) solution implemented later
from collections import defaultdict
data = open(FNAME).read().strip()

# digest the input into COUNTS of how many times each letter appears
counts = defaultdict(lambda: 0)
for c in data:
    counts[c] += 1

# in general, we want to stick with the letters we're on
# consuming all of them for six distance each
# and then move on to the furthest successor
part2 = 0
current = 'r'
while True:
    # consume all of the current value
    part2 += counts[current] * 6
    del counts[current]
    
    # terminate if there are no values left
    if len(counts) == 0:
        break
        
    # find the furthest successor
    # there's probably a more pythonic way to do this
    # but this is O(len(RAINBOW)), so it's fine
    dmax = 0
    for k in counts:
        if distance(current, k) > dmax:
            dmax = distance(current, k)
            kmax = k
    current = kmax # move here next
    part2 += dmax # include the distance we just moved
    counts[current] -= 1 # consume 1 for the hop; all the rest will be 6s
        
print("Part 2:", part2)
