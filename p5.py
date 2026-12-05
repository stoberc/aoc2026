FNAME = "in5.txt"

# for speed I just converted the input manually to the desired form,
# but afterwards wrote a general parser
ops = open(FNAME).read().split()
ops = [i[1:-1] for i in ops] # remove brackets

# convert everything to a tuple of the form (operator, operand1, operand2)
# operator is 'bksp', 'oct', '->', '*', '/', or 'cat' (concatenate digit)
# operands being optional 0, 1, or 2
ops2 = []
for op in ops:
    if '->' in op: # substitution operator
        temp = op.split('->')
        # operands stored as strings for convenience
        ops2.append(('->', temp[0], temp[1]))
    elif '*' in op: # multiplication operator
        ops2.append(('*', int(op[1:])))
    elif '/' in op: # division operator
        ops2.append(('/', int(op[1:])))
    elif op in '0123456789': # single-digit entry (concatenation)
        ops2.append(('cat', int(op)))
    else:
        assert op in 'bkspoct'
        ops2.append((op,))
ops = ops2
breakpoint()
 
# hard-coded personal input
#ops = (('bksp',), ('->', '0', '3'), ('*', 6), ('cat', 7), ('oct',), ('*', 8), ('cat', 1), ('->', '1', '9'), ('/', 2))
# hard-coded test input
#ops = (('bksp',), ('->', '1', '9'), ('*', 9), ('cat', 9), ('oct',), ('/', 2))
      
# apply an operation tuple to a particular value
def apply(op, v):
    if op[0] == 'bksp':
        return v // 10
    elif op[0] == 'oct':
        return int(oct(v)[2:])
    elif op[0] == '->':
        return int(str(v).replace(op[1], op[2]))
    elif op[0] == '*':
        return v * op[1]
    elif op[0] == 'cat':
        return v * 10 + op[1]
    elif op[0] == '/':
        return v // 2
    else:
        raise ValueError("Unrecognized op: " + op)

# keep track of all reachable values, and the current set of values after x keypresses
reachable = set([0])    
current_generation = set([0])

# now run for three generations to find all reachable values
for _ in range(3):
    next_generation = set() # set up the next gen
    for v in current_generation: # visit each value and apply all ops to it
        for op in ops:
            next_generation.add(apply(op, v))
    current_generation = next_generation
    reachable |= current_generation

part1 = sum(current_generation)
print("Part 1:", part1)

# think we could've just modified part 1,
# as no values exceeded four digits,
# but rewriting this method to make it more general
# implementing the four-digit restriction
def apply(op, v):
    if op[0] == 'bksp':
        r = v // 10
    elif op[0] == 'oct':
        r = int(oct(v)[2:])
    elif op[0] == '->':
        r = int(str(v).replace(op[1], op[2]))
    elif op[0] == '*':
        r = v * op[1]
    elif op[0] == 'cat':
        r = v * 10 + op[1]
    elif op[0] == '/':
        r = v // 2
    else:
        raise ValueError("Unrecognized op: " + op)
    if r < 10000:
        return r
    return v
    
# now keep track of all ever-visited nodes (aka reachable)
visited = set()
expandq = set([0]) # queue of values awaiting expansion
while expandq:
    v = expandq.pop()
    for op in ops:
        child = apply(op, v)
        if child not in visited:
            expandq.add(child)
    visited.add(v) # only mark it as visited once it's been expanded

part2 = sum(visited)
print("Part 2:", part2)
