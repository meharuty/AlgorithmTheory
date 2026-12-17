def build_automaton(pattern):
    transitions = [{} for _ in range(len(pattern) + 1)]
    fallback = 0
    for state, char in enumerate(pattern):
        next_fallback = transitions[fallback].get(char, 0)
        transitions[state][char] = state + 1
        transitions[state + 1] = transitions[next_fallback].copy()
        fallback = next_fallback
    return transitions


def find_matches(text, pattern):
    if not pattern:
        return list(range(len(text) + 1))

    transitions = build_automaton(pattern)
    state = 0
    matches = []

    for i, char in enumerate(text):
        state = transitions[state].get(char, 0)
        if state == len(pattern):
            matches.append(i - len(pattern) + 1)
    return matches


print(find_matches("abababacaba", "ababaca"))
