from collections import defaultdict, deque
from aoc_utils import *

FNAME = "in6.txt"
    
# create the graph in adjacency list format
graph = defaultdict(list)
for line in open(FNAME).read().splitlines():
    source, destinations = line.split('-')
    source = int(source)
    destinations = [int(i) for i in destinations.split(',')]
    for d in destinations:
        graph[source].append(d)
        graph[d].append(source)

# since it's a square, we can compute the side length
# + epsilon in case of floating point errors; 
# not sure if that's actually a risk here
side_length = int((len(graph)) ** 0.5 + 0.1)

# compute the distances from a source node to all other nodes using bfs
# then add it to a dictionary for subsequent lookup
# in other words, you can do distances[a][b]
# as long as you've previously called find_distances(a)
distances = {}
def find_distances(node):
    distances[node] = {node: 0}
    expandq = deque([node])
    while expandq:
        current = expandq.popleft()
        for neighbor in graph[current]:
            if neighbor not in distances[node]:
                distances[node][neighbor] = distances[node][current] + 1
                expandq.append(neighbor)

# find all corner vertices (two neighbors)
corners = []
for node in graph:
    if len(graph[node]) == 2:
        corners.append(node)

# arbitrarily focus on one corner
alpha = corners[0]
find_distances(alpha)

# find another corner that is adjacent to (vs. caticorner to) alpha
for beta in corners[1:]:
    if distances[alpha][beta] == side_length - 1:
        break
assert distances[alpha][beta] == side_length - 1
find_distances(beta)
        
# now check all the nodes 
# to find one that is precisely the right distance
# from both corners to imply it's in the center
center_found = False
for part1 in graph:
    if (distances[alpha][part1] == side_length - 1 and 
        distances[beta][part1] == side_length - 1):
        center_found = True
        break
assert center_found
print("Part 1:", part1) # s/b 849

# magic numbers from problem statement for part 2
x1, y1 = 47, 30
x2, y2 = 29, 59
x3, y3 = 56, 35

# find the other vertex like beta:
# a corner that is adjacent to (not caticorner to) alpha
for gamma in corners[::-1]: # reverse to find the OTHER one first
    if distances[alpha][gamma] == side_length - 1:
        break
assert distances[alpha][gamma] == side_length - 1
find_distances(gamma)

# find all points that are the desired distance from 1
# to potentially be alpha
alpha_candidates = []
for dx in range(distances[alpha][1]):
    dy = distances[alpha][1] - dx
    alpha_candidates.append((x1 + dx, y1 + dy))
    if dx != 0:
        alpha_candidates.append((x1 + dx, y1 - dy))
    alpha_candidates.append((x1 - dx, y1 + dy))
    if dy != 0:
        alpha_candidates.append((x1 - dx, y1 - dy))

# now check all of these to see if they are also the right distance
# from points 2 and 3
# since this is manhattan distance (plus the properties of points 1, 2, 3)
# there may be multiple such points (and in fact there are for my input)
# so we'll have to do some follow up checking in the loop
alpha_beta_found = False        
for xa, ya in alpha_candidates:
    if (abs(xa - x2) + abs(ya - y2) == distances[alpha][2] and
        abs(xa - x3) + abs(ya - y3) == distances[alpha][3]):
        
        #print("ALPHA AQUISITION:", xa, ya)
        
        # we have a candidate point for alpha,
        # now find if there's a corresponding beta
        # there are four candidates that are suitable distances from alpha
        # and above/below/left/right of it
        d = side_length - 1
        beta_candidates = [(xa + d, ya), (xa - d, ya), (xa, ya + d), (xa, ya - d)] 

        for xb, yb in beta_candidates:
            if (abs(xb - x1) + abs(yb - y1) == distances[beta][1] and
                abs(xb - x2) + abs(yb - y2) == distances[beta][2] and
                abs(xb - x3) + abs(yb - y3) == distances[beta][3]):
                    
                # given that this particular alpha location
                # ALSO has a suitable beta location
                # we have a guaranteed lock (I think)
                # so we can terminate the process, having successfully found
                # the locations of alpha and beta in master coordinates
                #print("BETA AQUISITION:", xb, yb)
                alpha_beta_found = True
                break

    if alpha_beta_found:
        break
assert alpha_beta_found
  
# find gamma's location  
# we could technically go straight to finding 2026 coordinates,
# basically find the two candidates that are the proper distance
# from alpha and beta, and then figure out which one is on the same
# side of them as points 1, 2, and 3
# but it's convenient to just figure out gamma's location and then triangulate
d = side_length - 1
if xa == xb:
    gamma_candidates = [(xa + d, ya), (xa - d, ya)] 
else:
    gamma_candidates = [(xa, ya + d), (xa, ya - d)] 

gamma_found = False   
for xg, yg in gamma_candidates:
    if (abs(xg - x1) + abs(yg - y1) == distances[gamma][1] and
        abs(xg - x2) + abs(yg - y2) == distances[gamma][2] and
        abs(xg - x3) + abs(yg - y3) == distances[gamma][3]):
            
        #print("GAMMA AQUISITION:", xg, yg)
        gamma_found = True
        break
assert gamma_found
         
# now find all points that are the desired distance from alpha
# to potentially be 2026
candidates = []
for dx in range(distances[alpha][2026]):
    dy = distances[alpha][2026] - dx
    candidates.append((xa + dx, ya + dy))
    if dx != 0:
        candidates.append((xa + dx, ya - dy))
    candidates.append((xa - dx, ya + dy))
    if dy != 0:
        candidates.append((xa - dx, ya - dy))
 
# then check which of them are also suitably distanced from beta and gamma
final_answer_found = False
for x2026, y2026 in candidates:
    if (abs(x2026 - xb) + abs(y2026 - yb) == distances[beta][2026] and
        abs(x2026 - xg) + abs(y2026 - yg) == distances[gamma][2026]):

        #print("2026 AQUISITION:", x2026, y2026)
        final_answer_found = True
        break
assert final_answer_found
print(f"Part 2: {x2026},{y2026}") # s/b 35,39
