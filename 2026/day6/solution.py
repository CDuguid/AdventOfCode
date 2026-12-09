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
