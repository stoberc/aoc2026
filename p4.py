FNAME = "in4.txt"
    
codes = open(FNAME).read().splitlines()

# split up a code string into chunks of a particular size
# padding the tail with '?'
# eg chunks('abcdefghijk', 3) == ['abc', 'def', 'ghi', 'jk?'] 
def chunks(code, size):
    results = [[]]
    for c in code:
        if len(results[-1]) < size:
            results[-1].append(c)
        else:
            results.append([c])
    while len(results[-1]) < size:
        results[-1].append("?")
    return results
   
# returns true if all patterns in a list are compatible
# keeping in mind that "?" matches anything
# eg all_match(['abc', 'abc', 'abc']) == True
#    all_match(['abc', 'abc', 'abd']) == False
#    all_match(['ab?', 'a?c', '?bc']) == True
def all_match(chunks):
    for i in range(len(chunks[0])):
        x = set(chunk[i] for chunk in chunks)
        if len(x) > 2 or len(x) > 1 and '?' not in x:
            return False
    return True

# find the fewest number of instructions needed to print a particular code  
def shortest(code):
    for size in range(1, len(code)):
        if all_match(chunks(code, size)):
            return size
    return len(code)

part1 = sum(shortest(code) for code in codes)
print("Part 1:", part1)

code = ''.join(codes)
part2 = shortest(code)
print("Part 2:", part2)
