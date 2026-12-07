from read_files import get_2d_lists
from collections import defaultdict
import statistics

testing = True  # used for debugging messages and to pick the file
stage_2 = False  # used for more complex coding changes
aocDay = '6'
file2read = 'Data/Day' + aocDay + '_Sample.txt' if testing else 'Data/Day' + aocDay + '_01.txt'

datapoints = []
mydatafile = get_2d_lists(file2read)

mypoints = defaultdict(list)

for aitems in mydatafile:
    thislist = aitems[0].split(',')
    for items in thislist:
        if "-" in items:
            anchor, value = items.split("-")
            datapoints.append(int(anchor))
        else:
            value = items
        mypoints[int(anchor)].append(int(value))
        mypoints[int(value)].append(int(anchor))
        datapoints.append(int(value))


corners = [k for k, v in mypoints.items() if len(v) == 2 ]
edges = [k for k, v in mypoints.items() if len(v) == 3 ]

top_edge = defaultdict(list)
for x in corners:
    next_list = mypoints[x]
    for items in next_list:
        find_next = items
        while (find_next not in corners)  :
            if items in edges:
                top_edge[x].append(mypoints[find_next])
                find_next = mypoints[items]
                print(f"Found next one --> {x}")
    print(f"{x}  -- > {mypoints[x]}")

