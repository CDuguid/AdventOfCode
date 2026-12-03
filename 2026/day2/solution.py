import re

with open("input.txt", "r") as f:
    input_data = [line.strip() for line in f]

def create_waypoints(instructions):
    return "roygbv" * len(instructions)

def steps_to_next_waypoint(instruction, waypoints):
    next_waypoint = waypoints[1:].find(instruction)
    return next_waypoint + 1

def find_total_steps(instructions, waypoints):
    total_steps = 0
    for instruction in instructions:
        steps = steps_to_next_waypoint(instruction, waypoints)
        total_steps += steps
        waypoints = waypoints[steps:]
    return total_steps

def convert_instructions_to_list(instructions):
    return [i for i in instructions]

def find_unique_instructions(instructions):
    unique_instructions = []
    for instruction in instructions:
        if instruction not in unique_instructions:
            unique_instructions.append(instruction)
    return unique_instructions

def sort_instructions_by_distance(unique_instructions, waypoints):
    distances = {}
    for instruction in unique_instructions:
        steps = steps_to_next_waypoint(instruction, waypoints)
        distances[instruction] = steps
    sorted_instructions = sorted(distances.items(), key=lambda x: x[1], reverse=True)
    return [pair[0] for pair in sorted_instructions]

def find_indices_by_instruction(instruction, instruction_list):
    return [i.start() for i in re.finditer(instruction, "".join(instruction_list))]

def sort_instruction_in_instructions(instruction_ranking, instruction_list):
    offset = 0
    for instruction in instruction_ranking:
        unsorted_indices = find_indices_by_instruction(instruction, instruction_list)
        for i in range(len(unsorted_indices)):
            temp = instruction_list[i + offset]
            instruction_list[i + offset] = instruction
            instruction_list[unsorted_indices[i]] = temp
        offset += instruction_list.count(instruction)
    return instruction_list


if __name__ == "__main__":
    original_instructions = input_data[0]
    waypoints = create_waypoints(original_instructions)
    total_steps = find_total_steps(original_instructions, waypoints)
    print("Part 1 =", total_steps)
    unique_instructions = find_unique_instructions(original_instructions)
    instruction_ranking = sort_instructions_by_distance(unique_instructions, waypoints)
    instruction_list = convert_instructions_to_list(original_instructions)
    sorted_instructions = sort_instruction_in_instructions(instruction_ranking, instruction_list)
    total_steps_2 = find_total_steps(sorted_instructions, waypoints)
    print("Part 2 =", total_steps_2)
