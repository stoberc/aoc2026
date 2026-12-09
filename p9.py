from aoc_utils import UP, DOWN, LEFT, RIGHT

FNAME = "in9.txt"

# load the grid from file
grid = [list(line) for line in open(FNAME).read().splitlines()]
HEIGHT = len(grid)
WIDTH = len(grid[0])

# input: a grid, and particular coordinates on the grid
# returns a set of all directions this component MUST be connected
# e.g. UP if there is a known component directly upwards that is expecting a connection
# LEFT if there is a known component directly leftwards that is expecting a connection
# there should always be two or less of these (since making three connections is impossible)
# so thrown an exception if there are more than two mandatory exceptions
# the optional parameter allows more than three, since his may come up
# during our proof by contradiction
# though maybe it's better to just have it throw the exception and then catch it...
def get_mandatory_connections(x, y, grid):
    connections = set()
    if x > 0 and grid[y][x - 1] in "FL-":
        connections.add(LEFT)
    if x < WIDTH - 1 and grid[y][x + 1] in "J7-":
        connections.add(RIGHT)
    if y > 0 and grid[y - 1][x] in "7F|":
        connections.add(UP)
    if y < HEIGHT - 1 and grid[y + 1][x] in "JL|":
        connections.add(DOWN)

    # this is important, because when testing theories about adding components in part 2
    # we may end up in a situation where we are overconstrained
    # and want to throw an exception when that happens    
    assert len(connections) <= 2
    return connections
    
# same as mandatory connections, except include OPTIONAL connections
# when there's a '.' next door
def get_available_connections(x, y, grid):
    connections = set()
    if x > 0 and grid[y][x - 1] in ".FL-":
        connections.add(LEFT)
    if x < WIDTH - 1 and grid[y][x + 1] in ".J7-":
        connections.add(RIGHT)
    if y > 0 and grid[y - 1][x] in ".7F|":
        connections.add(UP)
    if y < HEIGHT - 1 and grid[y + 1][x] in ".JL|":
        connections.add(DOWN)
    assert len(connections) > 1
    return connections

# input: a set consisting of two connections (e.g. UP and DOWN)
# return: the connector that connects those two directions (e.g. |)
def get_connector(connections: set):
    assert len(connections) == 2
    assert type(connections) == type(set())
    if connections == {UP, DOWN}:
        return "|"
    elif connections == {LEFT, RIGHT}:
        return "-"    
    elif connections == {LEFT, UP}:
        return "J"
    elif connections == {LEFT, DOWN}:
        return "7"
    elif connections == {RIGHT, UP}:
        return "L"
    elif connections == {RIGHT, DOWN}:
        return "F"
    else:
        raise ValueError("Unrecognized input to get_connector:", connections)       

# plural - return a list of ALL connectors compatible with at least two of the connections
# e.g. input: {UP, DOWN, LEFT} returns "|J7"
def get_connectors(connections: set):
    assert len(connections) >= 2
    assert type(connections) == type(set())
    connectors = ""
    if {UP, DOWN} <= connections:
        connectors += "|"
    elif {LEFT, RIGHT} <= connections:
        connectors += "-"    
    elif {LEFT, UP} <= connections:
        connectors += "J"
    elif {LEFT, DOWN} <= connections:
        connectors += "7"
    elif {RIGHT, UP} <= connections:
        connectors += "L"
    elif {RIGHT, DOWN} <= connections:
        connectors += "F"
    else:
        raise ValueError("Unrecognized input to get_connector:", connections)
    return connectors
    
# compute the overall cost for the grid based on the problem statement
COSTS = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
def get_cost(grid):
    cost = 0
    for x in range(WIDTH):
        for y in range(HEIGHT):
            if grid[y][x] in COSTS:
                cost += COSTS[grid[y][x]] * (1 + y + 1000 * x)
    return cost

# make ONE pass through the entire grid,
# adding in any components that are mandated by necessity
# returns True if any changes have been made
# this would probably be way more efficient 
# if we immediately checked neighbors (rather than re-scanning the entire grid)
# update: tried it, and didn't actually seem to make any notable difference
def update(grid):

    changed = False
    for x in range(WIDTH):
        for y in range(HEIGHT):
            if grid[y][x] == '.':
                connections = get_mandatory_connections(x, y, grid)
                if len(connections) == 2:
                    grid[y][x] = get_connector(connections)
                    changed = True
                    continue
                connections = get_available_connections(x, y, grid)
                if len(connections) == 2:
                    grid[y][x] = get_connector(connections)
                    changed = True
                    continue
    return changed    
    
# update until no further updates are possible    
while update(grid):
    pass

part1 = get_cost(grid)
print("Part 1:", part1) # s/b 8203509161

# render the grid (visualization)
# debug tool
# optional args to just look at a subset of the grid
def render(grid, startx = 0, endx = -1, starty = 0, endy = -1):
    if endx == -1:
        endx = WIDTH
    if endy == -1:
        endy = HEIGHT
    for row in grid[starty:endy]:
        print(''.join(row[startx:endx]))
    print()

# if you enter this piece, heading this direction,  and follow its shape, 
# you'll end up going that direction
# eg FOLLOW['7'][UP] == LEFT since entering a 7 while directed UP,
# causes you to face LEFT after passing through the component
FOLLOW = {'7':{UP:LEFT, RIGHT:DOWN}, 
          'L':{DOWN:RIGHT, LEFT:UP}, 
          'J':{RIGHT:UP, DOWN:LEFT},
          'F':{UP:RIGHT, LEFT:DOWN}}

# check if the grid has a loop starting at a particular component
# basic idea: start at the component in one of two arbitrary connections
# follow the path until we get back to where we started (loop == True)
# or until we go off the track ('.'), in which case it's incomplete (loop == False)        
def is_small_loop(x, y, grid):

    assert grid[y][x] in "-|FJL7"
    
    # pick one of two random starting directions suitable for the component
    if grid[y][x] in "-FL":
        direction = RIGHT
    elif grid[y][x] in "|7":
        direction = DOWN
    else:
        assert grid[y][x] == 'J'
        direction = UP
    startx, starty = x, y
        
    # keep going until reaching open component '.' or the start
    length = 0 # keep track of length since a maximal loop is significant
    while True:
        # advance to the next cell
        dx, dy = direction
        x += dx
        y += dy
        length += 1
        if grid[y][x] == '.':
            return False
        if (x, y) == (startx, starty):
            # if this loop is of maximal size, that's actually great: solution found
            if length == WIDTH * HEIGHT - sum(row.count("#") for row in grid):
                return False
            return True # otherwise we have a small (bad) loop
            
        # now turn if we need to
        if grid[y][x] in "7FJL":
            direction = FOLLOW[grid[y][x]][direction]
    
# take a grid and check if placing a particular component
# at some particular coordinates
# causes an immediate loop to form
# may also throw an exception if it leads to other varieties of contradictions
# in particular a cell that is triply constrained
def causes_immediate_loop(pc, x, y, grid):
    
    # need to deep copy the grid
    # for tentative changes
    tempgrid = []
    for row in grid:
        tempgrid.append(row[:])
    grid = tempgrid
    
    # now set the component and keep track of where we started
    grid[y][x] = pc
    basex, basey = x, y
    
    # add in any mandatorily implied components...
    while update(grid):
        pass
            
    # then go see if we ended up with a small loop
    return is_small_loop(basex, basey, grid)
    
changed = True
while changed:
    changed = update(grid) # standard update
    
    # now do a pass for any components forced by the one-giant-loop constraint
    for x in range(WIDTH):
        for y in range(HEIGHT):
            if grid[y][x] == '.':
                
                # if this cell has one mandatory constraint from a neighbor,
                # we can figure out candidate components to connect it
                # and try them one by one
                # if all but one lead to problems,
                # we know that this must be the correct component!
                mandatory_connections = get_mandatory_connections(x, y, grid)
                if len(mandatory_connections) == 1:
                    mandatory_connection = next(iter(mandatory_connections))
                    optional_connections = get_available_connections(x, y, grid) - mandatory_connections
                    
                    # combine the mandatory_connection w/ each optional connection
                    # to get a list of prospective_connectors for this cell
                    prospective_connectors = []
                    for oc in optional_connections:
                        prospective_connectors.append(get_connectors({mandatory_connection, oc}))
                    
                    # now retain just those connectors which don't lead to contradictions
                    great_connectors = []
                    for pc in prospective_connectors:
                        try:
                            if not causes_immediate_loop(pc, x, y, grid):
                                great_connectors.append(pc)
                        # if there's an exception it's because we reached some other
                        # flavor of contradiction then a suboptimal loop
                        # no action required--just don't add it to the list!
                        except: 
                            pass
                            
                    # if there is only one such connector, we've done it!
                    if len(great_connectors) == 1:
                        grid[y][x] = great_connectors[0]
                        while update(grid): # push the subsequent updates through
                            pass
                        changed = True
                        continue

part2 = get_cost(grid)
print("Part 2:", part2)

