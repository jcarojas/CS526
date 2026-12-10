import sys

def read_mountain():
    data = iter(sys.stdin.read().split())
    m = int(next(data))
    n = int(next(data))

    width = n + 2
    wall = float("inf")
    height = [wall] * (width * (m + 2))

    for row in range(1, m + 1):
        for col in range(1, n + 1):
            height[row * width + col] = int(next(data))

    return m, n, width, height

def longest_run(m, n, width, height):
    offsets = (-width - 1, -width, -width + 1,
               -1, 1,
               width - 1, width, width + 1)

    cells = []
    for row in range(1, m + 1):
        for col in range(1, n + 1):
            position = row * width + col
            cells.append((height[position], position))
    cells.sort()

    steps = [0] * len(height)
    longest = 0

    for here, cell in cells:
        best = 0
        for offset in offsets:
            neighbor = cell + offset
            if height[neighbor] < here and steps[neighbor] >= best:
                best = steps[neighbor] + 1
        steps[cell] = best
        if best > longest:
            longest = best

    return longest

def main():
    print(longest_run(*read_mountain()))

if __name__ == "__main__":
    main()
