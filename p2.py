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
