FNAME = "in4.txt"
    
codes = open(FNAME).read().splitlines()

# split up a code string into chunks of a particular size
# padding the tail with '?'
# eg chunks('abcdefghijk', 3) == ['abc', 'def', 'ghi', 'jk?'] 
def chunks(code, size):
    results = [code[i:i+size] for i in range(0, len(code), size)]
    while len(results[-1]) < size:
        results[-1] += '?'
    return results
   
# returns true if all patterns in a list are compatible
# keeping in mind that "?" matches anything
# eg all_match(['abc', 'abc', 'abc']) == True
#    all_match(['abc', 'abc', 'abd']) == False
#    all_match(['ab?', 'a?c', '?bc']) == True]
# this approach is somewhat inefficient:
# doesn't abandon the effort as soon as mismatch is found
# for a particular i
# should be extremely minor effect for our input sizes, though
def all_match(chunks):
    for i in range(len(chunks[0])):
        # find the set of all non ? values at index i in any chunk
        values = set(chunk[i] for chunk in chunks if chunk[i] != '?')
        if len(values) > 1:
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

# second approach: faster, but more convoluted and error-prone to code
# took me almost an hour to tweak
# basic idea: save time by not actually creating new lists
# and instead examining the original string
# also, abandon an attempt as soon as it's fruitless
def shortest(code):
    
    # loop over possible sizes to attempt, starting at 1
    for size in range(1, len(code)):
        # figure out if this size is compatible with the 1st character
        # ie if indices 0, size, size * 2, size * 3
        # all contain matching values (equal or wildcard ?)
        failure = False
        target = code[0]
        for i in range(size, len(code), size):
            # if we started with a wildcard, the first non-wildcard will be come the target
            if target == '?':
                target = code[i]
            # otherwise, the new character better be a wildcard or the same as the target
            elif code[i] != '?' and code[i] != target:
                failure = True
                break
        # if this size isn't compatible with the first character, move on to the next size
        if failure:
            continue
            
        # OK, we've found a size that's compatible with the first character,
        # now, see if it's compatible with all the *other* characters
        # in a similar fashion
        # check indices 1, 1 + size, 1 + 2 * size, ... to make sure they match
        # then indices  2, 2 + size, 2 + 2 * size, ...
        # if they all end up matching, we've succeeded in finding the minimal size!
        # otherwise, move on to the next candidate size
        for i in range(1, size):
            target = code[i]
            for j in range(i + size, len(code), size):
                if target == '?':
                    target = code[j]
                elif code[j] != '?' and code[j] != target:
                    failure = True
                    break
            # as soon as a single mismatch is found there's no point to keep looking
            if failure:
                break
                    
        if failure:
            continue
            
        return size
    
    # some codes have no opportunity for repetition,
    # and must simply be coded character by character in full
    return len(code)

part1 = sum(shortest(code) for code in codes)
print("Part 1:", part1)

code = ''.join(codes)
part2 = shortest(code)
print("Part 2:", part2)
