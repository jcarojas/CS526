import sys

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def main():
    data = []
    for line in sys.stdin:
        line = line.strip()
        if line:
            data.append(int(line))

    print(" ".join(str(x) for x in data))
    print(" ".join(str(x) for x in merge_sort(data)))

if __name__ == "__main__":
    main()
