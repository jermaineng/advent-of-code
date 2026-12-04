def find_hashes(input: str) -> list[tuple[int, int]]:
    grid = input.splitlines()
    rows, cols = len(grid), len(grid[0])

    pos = []
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == "#":
                pos.append((i, j))

    return pos


def part1(input: str):
    pos = find_hashes(input)
    hashes = set(pos)

    count = 0
    for i in range(len(pos)):
        for j in range(i + 1, len(pos)):
            r1, c1 = pos[i]
            r2, c2 = pos[j]
            if r2 != r1:
                break # pos is in row order, so the rest of this row's pairs are done
            length = c2 - c1

            if (r1 + length, c1) in hashes and (r1 + length, c2) in hashes:
                count += 1

    return count


def part2(input: str):
    pos = find_hashes(input)
    hashes = set(pos)

    count = 0
    for i in range(len(pos)):
        for j in range(i + 1, len(pos)):
            r1, c1 = pos[i]
            r2, c2 = pos[j]
            dr, dc = r2 - r1, c2 - c1

            if (r1 - dc, c1 + dr) in hashes and (r2 - dc, c2 + dr) in hashes:
                count += 1

            if (r1 + dc, c1 - dr) in hashes and (r2 + dc, c2 - dr) in hashes:
                count += 1

    return count // 4 # each square is found from each of its 4 edges (excl duplicates)