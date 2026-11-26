def lps_(pattern: str) -> list[int]:
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length > 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    return lps


def kmp(text: str, pattern: str) -> list[int]:
    if not pattern or len(pattern) > len(text):
        return []

    lps = lps_(pattern)
    matches: list[int] = []
    i = 0
    j = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == len(pattern):
                matches.append(i - j)
                j = lps[j - 1]
        elif j > 0:
            j = lps[j - 1]
        else:
            i += 1
    return matches


if __name__ == "__main__":
    text = "ababdcabcabababd"
    pattern = "ababd"
    print("LPS:", lps_(pattern))
    print("Matches:", kmp(text, pattern))
