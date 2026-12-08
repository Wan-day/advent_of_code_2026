from pathlib import Path

INPUT = Path(__file__).parent / "inputs" / "02.txt"


def parse(data: str):
    return data.strip().splitlines()


def part1(data) -> int:
    base_str: str = "roygbv"
    len_dict: dict[str, int] = {}
    count_dict: dict[str, int] = {}
    data = base_str[0] + data[0]

    for i in range(len(base_str)):
        for j in range(len(base_str)):
            if i < j:
                num: int = j - i
            else:
                num: int = len(base_str) - i + j
            len_dict.setdefault(
                    f"{base_str[i]}{base_str[j]}",
                    num)
    # print(data)

    while len(data) >= 2:
        if data[:2] in count_dict:
            count_dict[data[:2]] += 1
        else:
            count_dict.setdefault(data[:2], 1)
        data = data[1:]

    result: int = 0
    # print(len_dict)
    # print(count_dict)
    if count_dict:
        for key, value in count_dict.items():
            result += (len_dict[key] * int(value))
    return result


def part2(data) -> int:
    base_str: str = "roygbv"
    len_dict: dict[str, int] = {}
    count_dict: dict[str, int] = {}
    letter_dict: dict[str, int] = {}
    for letter in base_str:
        letter_dict.setdefault(letter, 0)
    data = base_str[0] + data[0]

    for i in range(len(base_str)):
        for j in range(len(base_str)):
            if i < j:
                num: int = j - i
            else:
                num: int = len(base_str) - i + j
            len_dict.setdefault(
                    f"{base_str[i]}{base_str[j]}",
                    num)

    for letter in data:
        if letter in letter_dict:
            letter_dict[letter] += 1
    new_data: str = base_str[0]
    # print(letter_dict)

    # Need to add the alg to optimize maximize the movement

    print(new_data)
    while len(new_data) >= 2:
        if new_data[:2] in count_dict:
            count_dict[new_data[:2]] += 1
        else:
            count_dict.setdefault(new_data[:2], 1)
        new_data = new_data[1:]

    result: int = 0
    # print(len_dict)
    # print(count_dict)
    if count_dict:
        for key, value in count_dict.items():
            result += (len_dict[key] * int(value))
    return result


if __name__ == "__main__":
    data = parse(INPUT.read_text())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))
