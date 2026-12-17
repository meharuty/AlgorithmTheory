def find_two_singles(numbers: list[int]) -> tuple[int]:
    xor_res = 0
    for number in numbers:
        xor_res ^= number

    bit = xor_res & -xor_res

    first = second = 0
    for number in numbers:
        if number & bit:
            first ^= number
        else:
            second ^= number
    return first, second


if __name__ == "__main__":
    print(find_two_singles([4, 2, 4, 7, 2, 9]))
