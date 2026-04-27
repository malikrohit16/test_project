def fibonacci_series(count):
    series = []
    first, second = 0, 1

    for _ in range(count):
        series.append(first)
        first, second = second, first + second

    return series


if __name__ == "__main__":
    print(fibonacci_series(10))
