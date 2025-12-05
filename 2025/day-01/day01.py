import copy
import math


def prepare_input(file):
    return [line.strip() for line in file]


def part_one(_input):
    current_number = 50
    count_zeros = 0

    for line in _input:
        direction = line[0]
        value = int(line[1:]) % 100
        current_number += value if direction == "R" else -value
        if current_number < 0:
            current_number += 100
        elif current_number > 99:
            current_number -= 100

        if current_number == 0:
            count_zeros += 1

    return count_zeros


def part_two(_input):
    current_number = 50
    count_zeros = 0

    for line in _input:
        direction = line[0]
        rotation = int(line[1:])
        count_zeros += math.floor(rotation / 100)
        value = rotation % 100
        current_number += value if direction == "R" else -value
        if current_number < 0:
            current_number += 100
            if current_number != 0 and current_number - 100 + value != 0:
                count_zeros += 1
        elif current_number > 99:
            current_number -= 100
            if current_number != 0 and current_number + 100 + value != 0:
                count_zeros += 1

        if current_number == 0:
            count_zeros += 1

    return count_zeros


if __name__ == '__main__':
    with open('input.txt', 'r') as f:
        _input = prepare_input(f)

    _input_copy = copy.deepcopy(_input)
    answer1 = part_one(_input_copy)
    print("Part one:")
    print("Answer: {}".format(answer1))
    print()
    answer2 = part_two(_input)
    print("Part two:")
    print("Answer: {}".format(answer2))
