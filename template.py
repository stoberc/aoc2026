import pdb
from collections import defaultdict, deque # usage: x = defaultdict(lambda: float('inf')) or defaultdict(list)
from aoc_utils import *
import re
from math import prod

FNAME = "in24.txt"
    
def parse_line(line):
    return int(line)
    #return [int(i) for i in re.findall('-?\d+', line)] # grab all the numbers

#chunks = [chunk.splitlines() for chunk in open(FNAME).read().split('\n\n')]
#data = [[parse_line(line) for line in chunk] for chunk in chunks]

data = [parse_line(line) for line in open(FNAME).read().splitlines()] # in chunks[0]]

#data = [int(i) for i in open(FNAME).read().split(',')]

#grid = [list(line) for line in open(FNAME).read().splitlines()]
#height = len(grid)
#width = len(grid[0])

#def inbounds(x, y):
#    return 0 <= x < width and 0 <= y < height

# create the graph in adjacency list format
# needs to be tuned to exact input format
# and whether graph is directed or not
#graph = defaultdict(list)
#for line in open(FNAME).read().splitlines():
#    source, destinations = line.split('-')
#    source = int(source)
#    destinations = [int(i) for i in destinations.split(',')]
#    for d in destinations:
#        graph[source].append(d)
#        graph[d].append(source) # undirected implied

# compute the distances from a source node to all other nodes using bfs
# then add it to a dictionary for subsequent lookup
# in other words, you can do distances[a][b]
# as long as you've previously called find_distances(a)
#distances = {}
#def find_distances(node):
#    distances[node] = {node: 0}
#    expandq = deque([node])
#    while expandq:
#        current = expandq.popleft()
#        for neighbor in graph[current]:
#            if neighbor not in distances[node]:
#                distances[node][neighbor] = distances[node][current] + 1
#                expandq.append(neighbor)
                
part1 = 0
print("Part 1:", part1)

part2 = 0
print("Part 2:", part2)

pdb.set_trace()
