import sys

def partition(arr, low, high):
    
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr):
    
    stack = [(0, len(arr) - 1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            p = partition(arr, low, high)
            stack.append((low, p - 1))
            stack.append((p + 1, high))
    return arr

def main():
    
    data = []
    for line in sys.stdin:
        line = line.strip()
        if line:
            data.append(int(line))

    print(" ".join(str(x) for x in data))
    quick_sort(data)
    print(" ".join(str(x) for x in data))

if __name__ == "__main__":
    main()
