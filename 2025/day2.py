def get_invalid_id_sum(puzzle_input):
    puzzle_input = puzzle_input.replace('\n', '').replace(' ', '')
    ranges = puzzle_input.split(',')

    total_sum = 0
    invalid_ids_found = []

    for range_str in ranges:
        if not range_str: continue

        start_str, end_str = range_str.split('-')
        start = int(start_str)
        end = int(end_str)

        for num in range(start, end + 1):
            s_num = str(num)
            length = len(s_num)

            if length % 2 == 0:
                half_len = length // 2
                first_half = s_num[:half_len]
                second_half = s_num[half_len:]

                if first_half == second_half:
                    total_sum += num
                    invalid_ids_found.append(num)

    return total_sum, invalid_ids_found

def get_invalid_id_sum_part2(puzzle_input):
    puzzle_input = puzzle_input.replace('\n', '').replace(' ', '')
    ranges = puzzle_input.split(',')

    total_sum = 0
    invalid_ids_found = []

    for range_str in ranges:
        if not range_str: continue

        start_str, end_str = range_str.split('-')
        start = int(start_str)
        end = int(end_str)

        for num in range(start, end + 1):
            s_num = str(num)
            length = len(s_num)

            is_invalid = False
            for pat_len in range(1, length // 2 + 1):
                if length % pat_len == 0:
                    pattern = s_num[:pat_len]
                    multiplier = length // pat_len
                    if pattern * multiplier == s_num:
                        is_invalid = True
                        break

            if is_invalid:
                total_sum += num
                invalid_ids_found.append(num)

    return total_sum, invalid_ids_found