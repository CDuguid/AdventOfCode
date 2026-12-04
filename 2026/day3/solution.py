with open("input.txt", "r") as f:
    input_data = [line.strip() for line in f]

def list_tree_locations(input_data):
    locations = []
    for i in range(len(input_data)):
        for j in range(len(input_data[i])):
            if input_data[i][j] == "#":
                locations.append((i, j))
    return locations

def list_potential_second_trees(location, locations):
    return [l for l in locations if l[0] == location[0] and l != location]

def calculate_remaining_required_corners(location_1, location_2):
    diff = location_2[1] - location_1[1]
    location_3 = (location_1[0] + diff, location_1[1])
    location_4 = (location_2[0] + diff, location_2[1])
    return [location_3, location_4]

def remaining_corners_exist(location_3, location_4, locations):
    return location_3 in locations and location_4 in locations

def calculate_squares_from_location(location_1, locations):
    second_trees = list_potential_second_trees(location_1, locations)
    squares = 0
    for location_2 in second_trees:
        remaining_corners = calculate_remaining_required_corners(location_1, location_2)
        location_3, location_4 = remaining_corners[0], remaining_corners[1]
        # second conjunct prevents double-counting: else a square from loc_1 gets picked up again from loc_4
        if remaining_corners_exist(location_3, location_4, locations) and location_1[0] < location_4[0]:
            squares += 1
    return squares

def calculate_all_squares(locations):
    total = 0
    for location in locations:
        total += calculate_squares_from_location(location, locations)
    return total

def list_rotated_second_trees(location_1, locations):
    second_locations = []
    for location_2 in locations:
        if location_1[1] < location_2[1] and location_1[0] <= location_2[0]:
            second_locations.append(location_2)
    return second_locations

def calculate_remaining_rotated_corners(location_1, location_2):
    diff_y = location_2[1] - location_1[1]
    diff_x = location_2[0] - location_1[0]
    location_3 = (location_1[0] + diff_y, location_1[1] - diff_x)
    location_4 = (location_2[0] + diff_y, location_2[1] - diff_x)
    return [location_3, location_4]

def calculate_rotated_squares_from_location(location_1, locations):
    second_trees = list_rotated_second_trees(location_1, locations)
    squares = 0
    for location_2 in second_trees:
        remaining_corners = calculate_remaining_rotated_corners(location_1, location_2)
        location_3, location_4 = remaining_corners[0], remaining_corners[1]
        # second conjunct prevents double-counting: else a square from loc_1 gets picked up again from loc_4
        if remaining_corners_exist(location_3, location_4, locations) and location_1[0] < location_4[0]:
            squares += 1
    return squares

def calculate_all_rotated_squares(locations):
    total = 0
    for location in locations:
        total += calculate_rotated_squares_from_location(location, locations)
    return total

if __name__ == "__main__":
    locations = list_tree_locations(input_data)
    print("Part 1:", calculate_all_squares(locations))
    print("Part 2:", calculate_all_rotated_squares(locations))
