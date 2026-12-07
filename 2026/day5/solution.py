import sys

def append(display, num):
    if display == "0":
        return num
    return display + num

def multiply(display, num):
    return str(int(display) * int(num))

def divide(display, num):
    return str(int(display) // int(num))

def replace(display, a, b):
    display_digits = [d for d in display]
    for i in range(len(display_digits)):
        if display_digits[i] == a:
            display_digits[i] = b
    return "".join(display_digits)

def oct(display):
    return format(int(display), "o")

def bksp(display):
    if len(display) == 1:
        return "0"
    return display[:-1]

def interpret_instructions(instructions):
    interpreted_instructions = []
    for instruction in instructions:
        if "bksp" in instruction:
            interpreted_instructions.append(["bksp"])
        elif "oct" in instruction:
            interpreted_instructions.append(["oct"])
        elif "->" in instruction:
            interpreted_instructions.append(["replace", instruction[1], instruction[4]])
        elif "/" in instruction:
            interpreted_instructions.append(["divide", instruction[2]])
        elif "*" in instruction:
            interpreted_instructions.append(["multiply", instruction[2]])
        else:
            interpreted_instructions.append(["append", instruction[1]])
    return interpreted_instructions

def apply_instruction(interpreted_instructions, index, display):
    if interpreted_instructions[index][0] == "bksp":
        return bksp(display)
    elif interpreted_instructions[index][0] == "oct":
        return oct(display)
    elif interpreted_instructions[index][0] == "replace":
        return replace(display, interpreted_instructions[index][1], interpreted_instructions[index][2])
    elif interpreted_instructions[index][0] == "divide":
        return divide(display, interpreted_instructions[index][1])
    elif interpreted_instructions[index][0] == "multiply":
        return multiply(display, interpreted_instructions[index][1])
    else:
        return append(display, interpreted_instructions[index][1])

def find_reachable_values(interpreted_instructions):
    values1 = []
    for i in range(len(interpreted_instructions)):
        display = "0"
        new_display = apply_instruction(interpreted_instructions, i, display)
        values1.append(new_display)
    
    values1 = list(set(values1))
    values2 = []
    for value in values1:
        for i in range(len(interpreted_instructions)):
            new_display = apply_instruction(interpreted_instructions, i, value)
            values2.append(new_display)
    
    values2 = list(set(values2))
    values3 = []
    for value in values2:
        for i in range(len(interpreted_instructions)):
            new_display = apply_instruction(interpreted_instructions, i, value)
            values3.append(new_display)
    
    return list(set(values3))

def sum_reachable_values(values):
    return sum([int(v) for v in values])


def find_recursive_values(interpreted_instructions, display):
    for i in range(len(interpreted_instructions)):
        new_display = apply_instruction(interpreted_instructions, i, display)
        if new_display not in encountered_values and len(new_display) <= 4:
            encountered_values.append(new_display)
            find_recursive_values(interpreted_instructions, new_display)


if __name__ == "__main__":
    # default limit is insufficient for part 2 recursion
    sys.setrecursionlimit(5000)
    with open("input.txt", "r") as f:
        input_data = [line.strip() for line in f]
    instructions = input_data[0].split(" ")
    interpreted_instructions = interpret_instructions(instructions)
    reachable_values = find_reachable_values(interpreted_instructions)
    total = sum_reachable_values(reachable_values)
    print("Part 1:", total)
    
    # would be nice to only mutate what I'm passing into the recursive func
    encountered_values = ["0"]
    find_recursive_values(interpreted_instructions, "0")
    total2 = sum_reachable_values(encountered_values)
    print("Part 2:", total2)
