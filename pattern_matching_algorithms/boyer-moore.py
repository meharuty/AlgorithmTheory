def bad_char_table(pattern: str) -> dict[str, int]:
    table = dict()
    length = len(pattern)

    for i in range(length - 1):
        value = length - i - 1
        table[pattern[i]] = value
    table[pattern[length - 1]] = length
    return table


def boyer_moore(text: str, pattern: str) -> int:
    t_len = len(text)
    p_len = len(pattern)

    if p_len > t_len or p_len == 0:
        return -1

    shift_tbl = bad_char_table(pattern)
    start = 0

    while start <= t_len - p_len:
        pos = p_len - 1
        while pos >= 0 and pattern[pos] == text[start + pos]:
            pos -= 1
        if pos < 0:
            return start

        bad_char = text[start + pos]
        chars_from_end = (p_len - 1) - pos
        if bad_char in shift_tbl:
            jmp = max(1, shift_tbl[bad_char] - chars_from_end)
        else:
            jmp = p_len
        start += jmp
    return -1


if __name__ == "__main__":
    text = "ababcabcabababd"
    pattern = "ababd"
    print("First match at:", boyer_moore(text, pattern))
