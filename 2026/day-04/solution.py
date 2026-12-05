def shortest(barcode):
    length = 1
    n = len(barcode)

    while length <= n:
        prog_can = True

        for i in range(length):
            curr_col = None

            for c in barcode[i::length]:
                if c == "?":
                    continue

                if curr_col is None:
                    curr_col = c
                elif curr_col != c:
                    prog_can = False # contains multiple colours so cannot single instruction
                    break

        if prog_can:
            return length

        length += 1


def part1(input):
    barcodes = input.splitlines()

    return sum(shortest(barcode) for barcode in barcodes)


def part2(input):
    barcode = input.replace("\n", "")

    return shortest(barcode)