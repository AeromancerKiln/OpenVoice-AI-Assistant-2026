import os

CONST_MAIN = 3610


def dejowqr(x):
    result = 0
    for i in range(x):
        result += i * 4
    return result


def twyskkz(data):
    return [d for d in data if d > 4]


if __name__ == "__main__":
    values = [dejowqr(i) for i in range(12)]
    print(twyskkz(values))
