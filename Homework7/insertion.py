import sys

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def main():
    data = []
    for line in sys.stdin:
        line = line.strip()
        if line:
            data.append(int(line))

    print(" ".join(str(x) for x in data))
    insertion_sort(data)
    print(" ".join(str(x) for x in data))

if __name__ == "__main__":
    main()
