import sys

class UnionFind:
    def __init__(self, count):
        self.parent = list(range(count))
        self.size = [1] * count

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        return True

def main():
    lines = [line.split() for line in sys.stdin.read().splitlines()]
    lines = [parts for parts in lines if parts]

    index = {}
    for name in lines[0]:
        if name not in index:
            index[name] = len(index)

    trails = []
    for position, parts in enumerate(lines[1:]):
        name_a, name_b, cost = parts[0], parts[1], parts[2]
        text = name_a + " " + name_b + " " + cost
        trails.append((int(cost), position, index[name_a], index[name_b], text))
    trails.sort()

    needed = len(index) - 1
    forest = UnionFind(len(index))
    paved = []
    total = 0

    if needed > 0:
        for cost, _, a, b, text in trails:
            if forest.union(a, b):
                paved.append(text)
                total += cost
                if len(paved) == needed:
                    break

    if len(paved) < needed:
        print("Cannot connect all sites")
        return

    print("Trails to pave:")
    for text in paved:
        print("  " + text)
    print("Total cost: " + str(total))

if __name__ == "__main__":
    main()
