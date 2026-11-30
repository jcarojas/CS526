import sys

BASE = 10

def counting_sort_by_digit(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * BASE

    for num in arr:
        count[(num // exp) % BASE] += 1

    for d in range(1, BASE):
        count[d] += count[d - 1]

    for i in range(n - 1, -1, -1):
        d = (arr[i] // exp) % BASE
        count[d] -= 1
        output[count[d]] = arr[i]

    return output

def radix_sort(arr):
    if not arr:
        return []

    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num

    result = arr[:]
    exp = 1
    
    while max_val // exp > 0:
        result = counting_sort_by_digit(result, exp)
        exp *= BASE

    return result

def main():
    
    data = []
    for line in sys.stdin:
        line = line.strip()
        if line:
            data.append(int(line))

    print(" ".join(str(x) for x in data))
    print(" ".join(str(x) for x in radix_sort(data)))

if __name__ == "__main__":
    main()
