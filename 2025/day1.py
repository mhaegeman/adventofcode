def solve_secret_entrance(input_data, start_position):
    current_pos = start_position
    zero_hits = 0

    instructions = input_data.strip().splitlines()

    for instruction in instructions:
        direction = instruction[0]
        distance = int(instruction[1:])

        if direction == 'R':
            current_pos = (current_pos + distance) % 100
        elif direction == 'L':
            current_pos = (current_pos - distance) % 100

        if current_pos == 0:
            zero_hits += 1

    return zero_hits

def solve_secret_entrance_part_two(input_data):
    current_absolute_pos = 50
    total_zeros = 0

    instructions = input_data.strip().splitlines()

    for instruction in instructions:
        direction = instruction[0]
        distance = int(instruction[1:])

        prev_pos = current_absolute_pos

        if direction == 'R':
            current_absolute_pos += distance

            hits = (current_absolute_pos // 100) - (prev_pos // 100)
            total_zeros += hits

        elif direction == 'L':
            current_absolute_pos -= distance

            hits = ((prev_pos - 1) // 100) - ((current_absolute_pos - 1) // 100)
            total_zeros += hits

    return total_zeros