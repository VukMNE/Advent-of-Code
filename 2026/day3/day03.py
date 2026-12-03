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
            d += 1

print("Total number of squares is:")
print(squares_count)
