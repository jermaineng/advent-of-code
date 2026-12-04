import re


def lines(data: str) -> list[str]:
    return data.splitlines()


def blocks(data: str) -> list[str]:
    return data.split("\n\n")


def ints(s: str) -> list[int]:
    return [int(x) for x in re.findall(r"-?\d+", s)]