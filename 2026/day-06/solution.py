from collections import defaultdict, deque

ORIENTATIONS = [
    lambda r, c: (r, c),
    lambda r, c: (r, -c),
    lambda r, c: (-r, c),
    lambda r, c: (-r, -c),
    lambda r, c: (c, r),
    lambda r, c: (c, -r),
    lambda r, c: (-c, r),
    lambda r, c: (-c, -r),
]

EXAMPLE_ANCHORS = {'1': (11, 20), '2': (10, 22), '3': (12, 20)}
INPUT_ANCHORS = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}

def parse(input):
    graph = defaultdict(set)

    for line in input.splitlines():
        a, b = line.split("-")
        for other in b.split(","):
            graph[a].add(other)
            graph[other].add(a)

    return graph

def bfs(graph, start):
    # multiusource bfs
    dist = {light: 0 for light in start}
    queue = deque(start)

    while queue:
        light = queue.popleft()

        for neighbour in graph[light]:
            if neighbour not in dist:
                dist[neighbour] = dist[light] + 1
                queue.append(neighbour)

    return dist


def part1(input):
    graph = parse(input)

    borders = []
    for light in graph:
        if len(graph[light]) < 4:
            borders.append(light)

    dist = bfs(graph, borders)

    return int(max(dist, key=dist.get))


def part2(input):
    graph = parse(input)

    corners = []
    for light in graph:
        if len(graph[light]) == 2:
            corners.append(light)

    a = corners[0]
    dist_a = bfs(graph, [a])
    b = min(corners[1:], key=dist_a.get) # find corner that is either same row or col as corner a
    dist_b = bfs(graph, [b])
    length = dist_a[b]

    def find_pos(light):
        r = (dist_a[light] + dist_b[light] - length) // 2
        c = (dist_a[light] - dist_b[light] + length) // 2

        return r, c

    if len(graph) == 9:
        anchors = EXAMPLE_ANCHORS
        goal = '7'
    else:
        anchors = INPUT_ANCHORS
        goal = '2026'

    for o in ORIENTATIONS:
        r, c = find_pos('1')
        r1, c1 = o(r, c)

        # calculate offset/shift assuming this orientation
        dr = anchors['1'][0] - r1
        dc = anchors['1'][1] - c1

        def get_pos(light):
            r, c = find_pos(light)
            rl, cl = o(r, c)

            return rl + dr, cl + dc

        if get_pos('2') == anchors['2'] and get_pos('3') == anchors['3']:
            r, c = get_pos(goal)

            return f"{r},{c}"