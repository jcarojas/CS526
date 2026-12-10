import sys

from running_median import MaxHeap

def solve():
    data = iter(sys.stdin.read().split())
    n = int(next(data))
    threshold = int(next(data))
    drain = int(next(data))
    arrivals = [(int(next(data)), int(next(data))) for _ in range(n)]

    cracks = MaxHeap()
    time = 0
    index = 0
    water = 0
    peak = 0
    total = 0

    while index < n or len(cracks) > 0:
        if len(cracks) == 0:
            next_time = arrivals[index][0]
            water = max(0, water - (next_time - time) * drain)
            time = next_time

        while index < n and arrivals[index][0] == time:
            size = arrivals[index][1]
            cracks.insert(size - time)
            total += size
            index += 1

        largest = cracks.extract_min() + time
        total -= largest
        water = max(0, water + total - drain)

        if water >= threshold:
            print("FLOOD")
            print(time)
            print(water)
            return

        peak = max(peak, water)
        total += len(cracks)
        time += 1

    print("SAFE")
    print(peak)

if __name__ == "__main__":
    solve()
