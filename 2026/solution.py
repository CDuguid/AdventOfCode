with open("input.txt", "r") as f:
    input_data = [line.strip() for line in f]

def create_count_dict(data):
    count_dict = {}
    for item in data:
        if item in count_dict:
            count_dict[item] += 1
        else:
            count_dict[item] = 1
    return count_dict

def list_top_3(count_dict):
    sorted_items = sorted(count_dict.items(), key=lambda x: x[1], reverse=True)
    return sorted_items[:3]

def list_bottom_3(count_dict):
    sorted_items = sorted(count_dict.items(), key=lambda x: x[1])
    return sorted_items[:3]

def calculate_total(sorted_items):
    total = 1
    for item in sorted_items:
        total *= int(item[0])
    return total



if __name__ == "__main__":
    count_dict = create_count_dict(input_data)
    top_3 = list_top_3(count_dict)
    bottom_3 = list_bottom_3(count_dict)
    print("Part 1: " + str(calculate_total(top_3)))
    print("Part 2: " + str(calculate_total(bottom_3)))
