tree_map = list()
with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        tree_row = line.strip()
        tree_map.append(list(tree_row))


w = len(tree_map[0])
h = len(tree_map)

squares_count = 0
# we will iterate through every point on the map.
# each time we are at a tree (#), we start searching for their vertical (below) and horizontal neighbors (to right of current position)
# in the search, we check one distance at a time. If we find two neighbors, one below and one to the right,
# then we have a square candidate. Once we have a square candidate, we check the element that is diagonal to our current position.
# if that node is also a tree we have a square.
for i in range(h):
    for j in range(w):
        if tree_map[i][j] != "#":
            continue
        current_node = tree_map[i][j]
        # search
        d = 1
        while d <= min(w - j - 1, h - i - 1):
            if tree_map[i + d][j] == "#" and tree_map[i][j + d] == "#":
                if tree_map[i+d][j+d] == "#":
                    # we have a square
                    squares_count += 1
            d2 = 1
            while d2 <= min(j, h - i - 1):
                if tree_map[i+d][j - d2] == "#" and tree_map[i+d2][j+d] == "#":
                    print('FOund the manhattan cornenrs')
                    print('Coordinates of current point: (' + str(i) + ', ' + str(j)+')')
                    print('Coordinates of bottom neighbor: (' + str(i+d) + ', ' + str(j-d2)+')')
                    print('Coordinates of top neighbor: (' + str(i+d2) + ', ' + str(j+d)+')')
                    i_bn = i + d
                    y_bn = j - d2

                    # control to not go over the bounds with 4th node
                    if i_bn + d2 < h and y_bn + d < w:
                        if tree_map[i_bn +d2][y_bn + d] == "#":
                            squares_count += 1
                            print("Increased square count to " + str(squares_count))
                            print('Coordinates of last neighbor: (' + str(i_bn +d2) + ', ' + str(y_bn + d) + ')')
                    else:
                        print("But the candidate for last corner is over the bounds of the map")
                    print("-----------------------------------------")
                d2 += 1

            d += 1
print("Total number of squares is:")
print(squares_count)
