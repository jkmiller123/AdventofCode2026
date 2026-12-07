from read_files import get_1line
from itertools import chain, combinations

testing = False  # used for debugging messages and to pick the file
stage_2 = False  # used for more complex coding changes
aocDay = '5'
file2read = 'Data/Day' + aocDay + '_Sample.txt' if testing else 'Data/Day' + aocDay + '_01.txt'

somedata = get_1line(file2read)
buttons = somedata[0].replace("[", "").replace("]", "").split()
total = 0

def press_button(total, presses):
    if '*' in presses:
        total *= int(presses.replace("*", ""))
    elif '/' in presses:
        total =  total //  int(presses.replace("/", ""))
    elif '->' in presses:
        ls, rs  = presses.split("->")
        total = int(str(total).replace(ls, rs))
    elif 'oct' in presses:
        total = int(format(total, 'o'))
    elif 'bksp' in presses:
        total = int(total / 10)
    else:
        total = total * 10 + int(presses)
    return total

total = 0

possible_values = set()

for press1 in buttons:
    total = press_button(0, press1)
    possible_values.add(total)
    button_press = 1
    for press2 in buttons:
        button_press += 1
        new_total = press_button(total, press2)
        possible_values.add(new_total)
        for press3 in buttons:
            newest_total = press_button(new_total, press3)
            possible_values.add(newest_total)

grand_total = 0
for values in sorted(possible_values):
    grand_total += values

####### Part 2

possible_values2 = set()
possible_values2.add(0)
more_to_find = True
while more_to_find:
    pv2 = set()
    for start_value in possible_values2:
        for press in buttons:
            tmp_total = press_button(start_value, press)
            if tmp_total <= 9999 and tmp_total not in possible_values2 :
                pv2.add(tmp_total)
    if len(pv2) == 0:
        more_to_find = False
    else:
        print(f"Number of items = {len(possible_values2)}")
        for items in pv2:
            possible_values2.add(items)
        pv2.clear()

grand_total2 = 0
for value in sorted(possible_values2):
    grand_total2 += value
print(f"Grand total part 1 = {grand_total}")
print(f"Grand Total part 2 = {grand_total2}")