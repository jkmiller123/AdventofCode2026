testing = False # used for debugging messages and to pick the file
stage_2 = False  # used for more complex coding changes
aocDay = '2'
file2read = 'Data/Day' + aocDay + '_Sample.txt' if testing else 'Data/Day' + aocDay + '_01.txt'

from read_files import get_1line
amap = [ [6, 1, 2, 3, 4, 5],
       [5, 6, 1, 2, 3, 4],
       [4, 5, 6, 1, 2, 3],
       [3, 4, 5, 6, 1, 2],
       [2, 3, 4, 5, 6, 1],
       [1, 2, 3, 4, 5, 6] ]

order = {"r": 0, "o":6 , "y": 5, "g": 4, "b": 3, "v": 2}
from enum import Enum
class key(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5

someData = get_1line(file2read)
part1Data = someData[0]
part2Data = sorted(part1Data, key=lambda x: order.get(x,999))

print(f"{part2Data}")
part1Distance = 0
current_loc = 'r'
for letter in part1Data:
    part1Distance += amap[key[current_loc].value][key[letter].value]
    current_loc = letter
part2Distance = 0
current_loc = 'r'
for letter in part2Data:
    if (testing):
            (f"{current_loc} {letter} {amap[key[current_loc].value][key[letter].value]}")
    part2Distance += amap[key[current_loc].value][key[letter].value]
    current_loc = letter

print(f"{part2Distance}")
