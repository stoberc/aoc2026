FNAME = "in8.txt"
    
lines = open(FNAME).read().splitlines()
SEED = lines[0].split()[-1]
START = int(lines[1].split()[-1])
PWLENGTH = int(lines[2].split()[-1])

# naive approach
# hard to explain this, but basically follow the algorithm:
# append the reversed series of 1 characters starting at natural index 1 (0)
# then append the reverse series of 2 characters starting at natural index (1)
# etc.
# until the length is sufficient to access the password
# this raw approach only works for comparatively small n-2
# because it manually builds the entire string
pw = SEED
n = 2
pw += pw[0]
while len(pw) < START + PWLENGTH:
    pw += pw[(2*n-2):(n-2):-1]
    n += 1
    
part1 = pw[START-1:START+PWLENGTH-1]
print("Part 1:", part1) # s/b shjgrcqwhjqcshqc

# for part 2, the problem statement indicates there's a fixed offset to start
OFFSET = 100000000000000

# compute which character will be present at index i
def get_char(i):
    # easy if it's in the seed!
    # recursion base case
    if i < len(SEED):
        return SEED[i]
        
    # well, what length segment does it come from?
    # does it come from the length 17 segment? The length 461 segment?
    # key idea: there is a fixed seed, then a 1-chunk, a 2-chunk, a 3-chunk:
    # abcde 1 22 333 4444 55555 ...
    # so we really need to solve this equation to figure out what length segment (n)
    # creates index i:
    # len(seed) + 1 + 2 + 3 + ... + n = i
    # len(seed) + n(n-1) / 2 = i
    # solve for n and we get this:
    n = int((2 * i - 2 * len(SEED) + 0.25) ** 0.5 + 0.5)
    # without the int, we might get an answer like 268.9, 
    # meaning it's part way through the 268 length segment
    
    # OK, so now we know which segment we came from,
    # we need to figure out *where* in that segment we came from
    # step 1 is figure out where the segment of this length actually begins:
    first_index_for_this_n = len(SEED) + n * (n - 1) // 2
    
    # now figure out how far into that segment we are, accounting for the reversal
    my_index_for_this_n = n - 1 - (i - first_index_for_this_n)
    
    # now the segment of length n starts at index n - 1
    # and we have to advance a bit to our specific index
    return get_char(n - 1 + my_index_for_this_n) # recurse
    
# now build the desired password character by character
def get_pw(start, length):
    # -1 to convert natural indexing to 0-based as in problem statement
    return ''.join(get_char(i) for i in range(start - 1, start + length - 1))

part1 = get_pw(START, PWLENGTH) 
print("Part 1:", part1)
    
part2 = get_pw(OFFSET + START, PWLENGTH)
print("Part 2:", part2)
