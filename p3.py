FNAME = "in3.txt"

grid = [list(line) for line in open(FNAME).read().splitlines()]
height = len(grid)
width = len(grid[0])

def inbounds(x, y):
    return 0 <= x < width and 0 <= y < height

part1 = 0
# loop until you find a #
for y in range(height):
    for x in range(width):
        if grid[y][x] == '#':
            # then loop over the rest of the row until you find another #
            # this is potentially the top of a square
            for x2 in range(x + 1, width):
                if grid[y][x2] == '#':
                    d = x2 - x # side length of the potential square
                    # check if the other two vertices exist to complete the square
                    if inbounds(x + d, y + d) and grid[y + d][x] == '#' and grid[y + d][x + d] == '#':
                        part1 += 1                        
print("Part 1:", part1)

part2 = 0
# loop until you find a #
for y in range(height):
    for x in range(width):
        if grid[y][x] == '#':
            # then loop over the rest of the row
            # AND the rows below it (but still to the right of the initial vertex
            # until you find another #
            # this is potentially the top / top-right vertex of a square
            for x2 in range(x + 1, width):
                for y2 in range(y, height):
                    if grid[y2][x2] == '#':
                        # check if the other two vertices exist to complete the square
                        dx = x2 - x
                        dy = y2 - y
                        if inbounds(x - dy, y + dx) and grid[y + dx][x - dy] == '#' and inbounds(x + dx - dy, y + dx + dy) and grid[y + dx + dy][x + dx - dy] == '#':
                            part2 += 1  
print("Part 2:", part2)

#       dx
#....#-----....        (x, y)
#..........|... dy
#..........#...        (x + dx, y + dy)
#..............
#..............
#..............
#..#...........        (x - dy, y + dx)
#.............
#........#.....        (x + dx - dy, y + dx + dy) 
