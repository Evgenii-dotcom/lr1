def squares_dict(n):
    result = {}
    for x in range(1, n + 1):
        result[x] = x ** 2
    return result

n = int(input())
print(squares_dict(n))