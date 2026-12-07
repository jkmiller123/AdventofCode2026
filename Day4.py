import math
from read_files import get_1line

testing = True  # used for debugging messages and to pick the file
stage_2 = False  # used for more complex coding changes
aocDay = '4'
file2read = 'Data/Day' + aocDay + '_Sample.txt' if testing else 'Data/Day' + aocDay + '_01.txt'


# methodology
#  1. find out if all the colours are the same , including ?
#  2. start with a pattern of two and see if it repeats itself
#  3. keep adding one more to see until its solved
#
def all_same(aline):
    line_set = set(aline)  # get list of unique characters in the string
    if len(line_set) == 1:
        return True
    elif len(line_set) == 2 and '?' in line_set:
        return True
    else:
        return False


barcodes = get_1line(file2read)
for line in barcodes:
    len_of_line = len(line)
    if all_same(line):
        num_characters = 1
        print(f"Found one")
    else:
        found = False  # Stop if the pattern has been found
        more_to_search = True  # Stop if there are no more kingdoms to search
        pattern_len = 0  # start at zero because first step in loop is to add 1
        while not found and more_to_search:
            pattern_len += 1
            if pattern_len >= len_of_line:
                more_to_search = False
                break

            search_pattern = line[0: pattern_len]
            start_search = 0
            end_search = math.ceil(len_of_line / pattern_len)  # how many loops
            for a in range(start_search, end_search):
                for b in range(0, pattern_len):
                    if search_pattern[b] == line[a * pattern_len + b]:
                        print(f"{search_pattern}")
