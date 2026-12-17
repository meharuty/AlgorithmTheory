def find_single(numbers: list[int]) -> int:
    res = 0
    for number in numbers:
        res ^= number
    return res


if __name__ == "__main__":
    print(find_single([4, 2, 4, 7, 2, 8, 8]))
