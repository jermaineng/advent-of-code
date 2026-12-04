POS = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
REARRANGED = "rvbgyo"

def find_dist(s: str):
    dist = 0
    prev = "r"
    for c in s:
        if prev != c:
            dist += (POS[c] - POS[prev]) % 6
        else:
            dist += 6
            
        prev = c

    return dist


def part1(input: str):
    return find_dist(input)


def part2(input: str):
    return find_dist(sorted(input, key=REARRANGED.index))