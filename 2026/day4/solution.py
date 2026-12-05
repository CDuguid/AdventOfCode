def build_pattern(barcode):
    max_len = len(barcode)
    current_len = 1
    while current_len <= max_len:
        pattern = barcode[:current_len]
        extended_pattern = pattern
        while len(extended_pattern) < max_len:
            extended_pattern += pattern
            if len(extended_pattern) > max_len:
                extended_pattern = extended_pattern[:max_len]
        if pattern_matches_barcode(extended_pattern, barcode):
            return pattern
        current_len += 1

def pattern_matches_barcode(extended_pattern, barcode):
    return extended_pattern == barcode

def calculate_instruction_length(pattern):
    return len(pattern)

def replace_letter(barcode, letter):
    return barcode[:barcode.find("?")] + letter + barcode[barcode.find("?") + 1:]

def unknown_present_in_candidates(barcode_candidates):
    for index in range(len(barcode_candidates)):
        if barcode_candidates[index].find("?") != -1:
            return index
    return -1

def add_new_candidates_to_list(new_candidates, barcode_candidates):
    for candidate in new_candidates:
        barcode_candidates.append(candidate)
    return barcode_candidates

def replace_next_unknown_letter(barcode):
    new_candidates = []
    for letter in LETTERS:
        new_candidate = replace_letter(barcode, letter)
        new_candidates.append(new_candidate)
    return new_candidates

def find_min_instructions_for_barcode(barcode):
    candidates = [barcode]
    while True:
        next_unknown = unknown_present_in_candidates(candidates)
        if next_unknown == -1:
            break
        new_candidates = replace_next_unknown_letter(candidates[next_unknown])
        candidates = add_new_candidates_to_list(new_candidates, candidates)
        candidates.pop(next_unknown)

    pattern_lengths = {}

    for candidate in candidates:
        pattern = build_pattern(candidate)
        length = calculate_instruction_length(pattern)
        pattern_lengths[pattern] = length
    
    sorted_lengths = sorted(pattern_lengths.items(), key=lambda x: x[1])
    return sorted_lengths[0][1]

def find_total_instructions(input_data):
    total = 0
    for barcode in input_data:
        total += find_min_instructions_for_barcode(barcode)
    return total


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        input_data = [line.strip() for line in f]

    LETTERS = ["r", "o", "y", "g", "b", "v"]

    total = find_total_instructions(input_data)
    print("Part 1:", total)
    # this took ~8min; needs significant efficiency upgrade before tackling part 2 -- which will be worse
