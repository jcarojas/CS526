import sys

class InvalidInput(Exception):
    pass

def parse(lines):
    if not lines:
        raise InvalidInput("the input is empty; the first line must be a positive integer n")

    first = lines[0].strip()
    if first == "" or any(ch not in "0123456789" for ch in first) or int(first) <= 0:
        raise InvalidInput("the first line must be a positive integer n, but got '%s'" % first)
    n = int(first)

    person_lines = lines[1:]
    if len(person_lines) != 2 * n:
        raise InvalidInput("expected exactly %d person lines (n = %d) but found %d"
                           % (2 * n, n, len(person_lines)))

    rows = [line.split() for line in person_lines]
    names = [row[0] for row in rows]

    seen = set()
    for name in names:
        if name in seen:
            raise InvalidInput("the name '%s' appears more than once as a person" % name)
        seen.add(name)

    men = names[:n]
    women = names[n:]
    men_set = set(men)
    women_set = set(women)

    men_prefs = []
    for i in range(n):
        prefs = rows[i][1:]
        if len(prefs) != n or set(prefs) != women_set:
            raise InvalidInput("the list for man '%s' must contain each of the %d women exactly once"
                               % (men[i], n))
        men_prefs.append(prefs)

    women_prefs = []
    for i in range(n):
        prefs = rows[n + i][1:]
        if len(prefs) != n or set(prefs) != men_set:
            raise InvalidInput("the list for woman '%s' must contain each of the %d men exactly once"
                               % (women[i], n))
        women_prefs.append(prefs)

    return n, men, women, men_prefs, women_prefs

def gale_shapley(n, men, women, men_prefs, women_prefs):
    """Men-proposing Gale-Shapley. Returns husband[w] = index of the man matched to woman w."""
    man_index = {name: i for i, name in enumerate(men)}
    woman_index = {name: i for i, name in enumerate(women)}

    prefs_m = [[woman_index[w] for w in prefs] for prefs in men_prefs]

    rank = [[0] * n for _ in range(n)]
    for w in range(n):
        for position, name in enumerate(women_prefs[w]):
            rank[w][man_index[name]] = position

    next_choice = [0] * n
    husband = [-1] * n
    free_men = list(range(n - 1, -1, -1))

    while free_men:
        m = free_men[-1]
        if next_choice[m] >= n:
            free_men.pop()
            continue

        w = prefs_m[m][next_choice[m]]
        next_choice[m] += 1

        current = husband[w]
        if current == -1:
            husband[w] = m
            free_men.pop()
        elif rank[w][m] < rank[w][current]:
            husband[w] = m
            free_men.pop()
            free_men.append(current)

    return husband

def main():
    lines = []
    for line in sys.stdin:
        if line.strip():
            lines.append(line.rstrip("\n").rstrip())

    try:
        n, men, women, men_prefs, women_prefs = parse(lines)
    except InvalidInput as err:
        print("Error: invalid input - %s" % err)
        sys.exit(1)

    husband = gale_shapley(n, men, women, men_prefs, women_prefs)

    for line in lines:
        print(line)
    for w in range(n):
        print(men[husband[w]], women[w])

if __name__ == "__main__":
    main()
