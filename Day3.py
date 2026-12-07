testing = True # used for debugging messages and to pick the file
stage_2 = False  # used for more complex coding changes
aocDay = '3'
file2read = 'Data/Day' + aocDay + '_Sample.txt' if testing else 'Data/Day' + aocDay + '_01.txt'

from read_files import get_list_of_coordinates

s_maze, rows, cols =  get_list_of_coordinates(file2read, "#")
# 1,1 -- 1, 4
# 4,1 -- 4, 4
for col in s_maze:
    num_trees_in_row = len(s_maze[col])
    for counter1 in range(num_trees_in_row - 1 ) :
        left_top_corner = (col, s_maze[col][counter1])
        for y in range(counter1 + 1, num_trees_in_row):
            left_bottom_corner = (col, s_maze[col][y])
            distance_between_trees = s_maze[col][y] - left_top_corner[1]
            # check for right_top_corner
            rtc = False
            rbc = False
            if left_top_corner[1] + distance_between_trees in s_maze[col]:
                right_top_corner = (col  + distance_between_trees , left_top_corner[1])
                rtc = True
            if col+ distance_between_trees in s_maze and left_bottom_corner[1] + distance_between_trees in s_maze[col]:
                right_bottom_corner = (col + distance_between_trees , left_bottom_corner[1]  )
                rbc = True
            if (rbc & rtc):
                print(f"found  {left_top_corner} & {right_top_corner}  ")
                print(f"found  {left_bottom_corner} & {right_bottom_corner}  ")
                print(f"")

