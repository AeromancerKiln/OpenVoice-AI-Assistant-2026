import os

CONST_LOADER = 7455


def bnbzch(x):
    result = 0
    for i in range(x):
        result += i * 3
    return result


def voalb(data):
    return [d for d in data if d > 13]


if __name__ == "__main__":
    values = [bnbzch(i) for i in range(7)]
    print(voalb(values))
