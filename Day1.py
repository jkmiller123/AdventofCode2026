testing = False # used for debugging messages and to pick the file
stage_2 = False  # used for more complex coding changes
aocDay = '1'
file2read = 'Data/Day' + aocDay + '_Sample.txt' if testing else 'Data/Day' + aocDay + '_01.txt'
# https://adventofcode.com/2026/day/1

from itertools import islice
from read_files import get_1line
datarows = get_1line(file2read)
idCounts = {}
for a in datarows:
    if a in idCounts:
        idCounts[a] += 1
    else:
        idCounts[a] = 1

idPart1 = dict(sorted(idCounts.items(), key=lambda item: item[1], reverse=True))
idPart2 = dict(sorted(idCounts.items(), key=lambda item: item[1], reverse=False))

grandtotal = 1
for k,v in islice(idPart1.items(), 3):
    grandtotal = grandtotal * int(k)
    print(f"{k}, {v}")

grandtotal_part2 = 1
for k,v in islice(idPart2.items(), 3):
    grandtotal_part2 = grandtotal_part2 * int(k)
    print(f"{k}, {v}")

print(f"Combined IDs for part1 = {grandtotal}")
print(f"Combined IDs for part2 = {grandtotal_part2}")
