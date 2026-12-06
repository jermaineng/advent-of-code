def parse(input):
    return [i[1:-1] for i in input.split()]

def to_oct(n):
    return int(oct(n)[2:])

def bkskip(n):
    return n // 10

def replace(n, button):
    a, b = button.split("->")
    return int(str(n).replace(a, b))

def multiply(n, button):
    k = int(button[1:])
    return n * k

def divide(n, button):
    k = int(button[1:])
    return n // k

def press(n, button):
    if button == "oct":
        return to_oct(n)
    elif button == "bksp":
        return bkskip(n)
    elif "->" in button:
        return replace(n, button)
    elif button[0] == "*":
        return multiply(n, button)
    elif button[0] == "/":
        return divide(n, button)
    else:
        return n * 10 + int(button)

def part1(input):
    buttons = parse(input)
    seen, frontier = {0}, {0}

    for _ in range(3):
        new = set()

        for num in frontier:
            for button in buttons:
                curr = press(num, button)

                if curr not in seen:
                    new.add(curr)
        
        seen.update(new)
        frontier = new # update with new set for next key press

    return sum(seen)


def part2(input):
    buttons = parse(input)
    seen, frontier = {0}, {0}

    while frontier:
        new = set()

        for num in frontier:
            for button in buttons:
                curr = press(num, button)

                if curr <= 9999 and curr not in seen:
                    new.add(curr)
        
        seen.update(new)
        frontier = new # update with new set for next key press

    return sum(seen)