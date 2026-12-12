from collections import defaultdict
from math import sqrt

def build_connections(input_data):
    connections = defaultdict(list)

    for datum in input_data:
        first = datum.split("-")[0]
        remainder = datum.split("-")[1].split(",")
        for n in remainder:
            connections[first].append(n)
            connections[n].append(first)
    
    return connections

def find_edge_size(connections):
    return int(sqrt(int(len(connections))))

def find_corners(connections):
    return [l for l, cons in connections.items() if len(cons) == 2]

def find_sides(connections):
    return [l for l, cons in connections.items() if len(cons) == 3]

def build_first_row(connections, corners, sides, edge_size):
    first_row = [min(corners)]
    already_placed.append(min(corners))
    for _ in range(edge_size - 1):
        prev = first_row[-1]
        for conn in connections[prev]:
            if conn in first_row:
                continue
            if len(first_row) < edge_size - 1 and conn in sides:
                first_row.append(conn)
                already_placed.append(conn)
                break
            if conn in corners:
                first_row.append(conn)
                already_placed.append(conn)
                break
    
    return first_row

def build_row(connections, edge_size, prev_row):
    row = []
    upper_conn = prev_row[0]
    for conn in connections[upper_conn]:
        if conn not in already_placed:
            row.append(conn)
            already_placed.append(conn)
            break

    for n in range(1, edge_size - 1):
        upper_conn = prev_row[n]
        for conn in connections[upper_conn]:
            if conn not in already_placed and connected_to_already_placed(conn, connections):
                row.append(conn)
                already_placed.append(conn)
                break
    
    upper_conn = prev_row[edge_size - 1]
    for conn in connections[upper_conn]:
        if conn not in already_placed:
            row.append(conn)
            already_placed.append(conn)
            break
    
    return row

def connected_to_already_placed(conn, connections):
    for c in connections[conn]:
        if c in already_placed:
            return True
    return False

def build_grid(connections, corners, sides, edge_size):
    grid = []
    first_row = build_first_row(connections, corners, sides, edge_size)
    grid.append(first_row)
    for n in range(edge_size - 1):
        prev_row = grid[n]
        row = build_row(connections, edge_size, prev_row)
        grid.append(row)
    return grid

def find_middle(grid):
    i = (len(grid) - 1) // 2
    return grid[i][i]


def find_row_locations(light_1, light_2, grid):
    loc_1, loc_2 = None, None
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == light_1:
                loc_1 = (i, j)
            if grid[i][j] == light_2:
                loc_2 = (i, j)
            if loc_1 is not None and loc_2 is not None:
                return loc_1, loc_2

def predict_origin_coords(coords, loc):
    # predictions from lights 1 and 2 need to be the same
    return (coords[0] - loc[0], coords[1] - loc[1])

def rotate_grid(grid):
    return list(zip(*reversed(grid)))

def find_grid_rotation(coord_1, coord_2, grid):
    rotated_grid = grid[:]
    for rotations in range(1, 5):
        rotated_grid = rotate_grid(rotated_grid)
        loc_1, loc_2 = find_row_locations("1", "2", rotated_grid)
        origin_from_1 = predict_origin_coords(coord_1, loc_1)
        origin_from_2 = predict_origin_coords(coord_2, loc_2)
        if origin_from_1 == origin_from_2:
            return rotations
    return -1

def flip_grid_horizontally(grid):
    return [list(reversed(row)) for row in grid]

def flip_grid_vertically(grid):
    return [list(reversed(row)) for row in rotate_grid(rotate_grid(grid))]

def flip_grid_upwards_diagonal(grid):
    return [*zip(*grid)]

def flip_grid_downwards_diagonal(grid):
    return [*zip(*rotate_grid(rotate_grid(grid)))]

def find_light_coords(target_light, coord_1, coord_2, grid):
    # Completeness would require checking the flips as well as rotations
    # But since part 1's grid just needs rotating, can skip doing this to get to the answer
    rotations = find_grid_rotation(coord_1, coord_2, grid)
    for _ in range(rotations):
        grid = rotate_grid(grid)
    loc_1, target_row_location = find_row_locations("1", target_light, grid)
    origin_coords = predict_origin_coords(coord_1, loc_1)
    return origin_coords[0] + target_row_location[0], origin_coords[1] + target_row_location[1]

if __name__ == "__main__":
    with open("input.txt", "r") as f:
        input_data = [line.strip() for line in f]
    connections = build_connections(input_data)
    already_placed = []
    edge_size = find_edge_size(connections)
    corners = find_corners(connections)
    sides = find_sides(connections)

    grid = build_grid(connections, corners, sides, edge_size)

    middle = find_middle(grid)
    print("Part 1:", middle)

    ID_1_COORDS = (47, 30)
    ID_2_COORDS = (29, 59)

    part2 = find_light_coords("2026", ID_1_COORDS, ID_2_COORDS, grid)
    print("Part 2:", part2)
