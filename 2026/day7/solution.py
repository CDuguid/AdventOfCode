from z3 import *

def create_location_tracker(input_data):
    tracker = {}
    for line in input_data:
        if "is at" in line:
            words = line.split(" ")
            point = words[0]
            coords = words[3]
            tracker[point] = coords
    
    return tracker

def find_shovel(input_data):
    for line in input_data:
        if "SHOVEL" in line:
            words = line.split(" ")
            point_1 = words[3]
            point_2 = words[5]
            coords_1 = find_point(input_data, tracker, point_1)
            coords_2 = find_point(input_data, tracker, point_2)
            return determine_halfway(coords_1, coords_2)

def find_point(input_data, tracker, point):
    if point in tracker:
        return tracker[point]
    
    for line in input_data:
        words = line.split(" ")
        if words[0] == point:
            info_line = line
            break
    
    if "from" in info_line:
        next_point = words[-1]
        next_point_coords = find_point(input_data, tracker, next_point)
        coord_adjustment = words[2]
        adjusted_coords = adjust_coords(next_point_coords, coord_adjustment)
        tracker[point] = adjusted_coords
        return adjusted_coords
    
    if "between" in info_line:
        point_1 = words[3]
        point_2 = words[5]
        coords_1 = find_point(input_data, tracker, point_1)
        coords_2 = find_point(input_data, tracker, point_2)
        halfway = determine_halfway(coords_1, coords_2)
        tracker[point] = halfway
        return halfway

def adjust_coords(next_point_coords, coord_adjustment):
    x = str(int(next_point_coords.split(",")[0]) + int(coord_adjustment.split(",")[0]))
    y = str(int(next_point_coords.split(",")[1]) + int(coord_adjustment.split(",")[1]))
    return ",".join([x, y])

def determine_halfway(coords_1, coords_2):
    x = str((int(coords_1.split(",")[0]) + int(coords_2.split(",")[0])) // 2)
    y = str((int(coords_1.split(",")[1]) + int(coords_2.split(",")[1])) // 2)
    return ",".join([x, y])


# stuffing all the equations into the z3 constraint solver isn't the most inventive approach,
# though it easily solves part 1 as well (and is a cool tool)
# would be nicer to write a method to solve the relevant equations directly
# perhaps after; I'm sick of this problem for now

def add_equations(input_data, solver, index):
    # the values are all integers, but using Int was getting the wrong results
    # possibly to do with the input having irrelevant noise in it
    for line in input_data:
        words = line.split(" ")

        if words[2] == "at":
            a = Real(f"{words[0]}")
            y = int(words[-1].split(",")[index])
            solver.add(a == y)
        
        if words[-2] == "from":
            a = Real(f"{words[0]}")
            b = Real(f"{words[-1]}")
            diff = int(words[2].split(",")[index])
            solver.add(a == b + diff)
        
        if words[2] == "between":
            a = Real(f"{words[0]}")
            b = Real(f"{words[3]}")
            c = Real(f"{words[5]}")
            solver.add(a == (b + c) / 2)

    return solver

def solve_for_point(input_data, point):
    x_solver = Solver()
    y_solver = Solver()

    x_solver = add_equations(input_data, x_solver, 0)
    y_solver = add_equations(input_data, y_solver, 1)
    X = Real("X")
    x_solver.check()
    y_solver.check()
    return f"{x_solver.model().eval(X)},{y_solver.model().eval(X)}"



if __name__ == "__main__":
    with open("input.txt", "r") as f:
        input_data = [line.strip() for line in f]
    
    tracker = create_location_tracker(input_data)
    shovel = find_shovel(input_data)
    print("Part 1:", shovel)

    x = solve_for_point(input_data, "X")
    print("Part 2:", x)
