"""Round 9 | Nine symbols, injective length-five words, one deletion.

Run with Python 3.9+ (standard library only). No solver or randomness.
Exhaust all necessary one-, two-, and three-symbol incidence tests for
leave sizes 4, 9, 14, 19. This does not decide whether size 600 is attained.
"""
from itertools import combinations, combinations_with_replacement, permutations


def interval(L, d, p, i, j, k):
    """Even triple intersection counts allowed by the eight Venn regions."""
    a, b, c = p[i][j], p[i][k], p[j][k]
    lo = max(0, a + b - d[i], a + c - d[j], b + c - d[k])
    hi = min(a, b, c, L - d[i] - d[j] - d[k] + a + b + c)
    return lo + lo % 2, hi - hi % 2


def matrices(L, d):
    """All pair matrices for fixed sorted degrees after local triple tests."""
    n = len(d)
    p = [[0] * n for _ in d]
    target = [3 * x for x in d]
    # Entries in columns after j can contribute at most capacity[j] to row i.
    capacity = [sum(x - x % 3 for x in d[j+1:]) for j in range(n)]

    def visit(i, j):
        if i == n:
            yield tuple(tuple(row) for row in p)
            return
        if j == n:
            if sum(p[i]) == target[i]:
                yield from visit(i + 1, i + 2)
            return
        lower = max(0, d[i] + d[j] - L)
        upper = min(d[i], d[j])
        for v in range(lower + (-lower) % 3, upper + 1, 3):
            p[i][j] = p[j][i] = v
            used = sum(p[i])
            if used <= target[i] <= used + capacity[j] and sum(p[j]) <= target[j]:
                # (i,j) completes exactly the triples (k,i,j) with k < i.
                for k in range(i):
                    lo, hi = interval(L, d, p, k, i, j)
                    if lo > hi:
                        break
                else:
                    yield from visit(i, j + 1)
            p[i][j] = p[j][i] = 0

    yield from visit(0, 1)


def passes_sums(L, d, p):
    """Each uncovered word containing i,j has exactly two other symbols."""
    vertices = range(len(d))
    for i, j in combinations(vertices, 2):
        low = high = 0
        for k in vertices:
            if k != i and k != j:
                a, b = interval(L, d, p, i, j, k)
                low += a
                high += b
        if not low <= 2 * p[i][j] <= high:
            return False
    return True


def census(L):
    profiles = local = survivors = 0
    for v in combinations_with_replacement(range(0, L+1, 4), 9):
        if sum(v) != 4 * L:
            continue
        profiles += 1
        # Zero-degree symbols contribute no incidences. Only d is sorted.
        d = tuple(x for x in reversed(v) if x)
        for p in matrices(L, d):
            local += 1
            if passes_sums(L, d, p):
                survivors += 1
                print('Surviving necessary conditions:', d, p)
    return profiles, local, survivors


def require(test, message):
    if not test:
        raise RuntimeError(message)


def controls():
    # With 24 uncovered words, all permutations of one four-set pass.
    d = (24,) * 4
    p = tuple(tuple(24 if i != j else 0 for j in range(4)) for i in range(4))
    require(p in matrices(24, d) and passes_sums(24, d, p), '24-word control failed')
    # Directly count unordered incidences of fixed subsets among all outputs.
    outputs = set(permutations(range(9), 4))
    totals = [sum(set(range(s)).issubset(w) for w in outputs) for s in range(4)]
    require(totals == [3024, 1344, 504, 144], 'Incidence count failed')
    # Check the fixed (0,0) checksum construction from the project README.
    covered = set()
    size = 0
    for w in permutations(range(9), 5):
        if sum(w) % 9 or sum(i for i in range(1, 5) if w[i-1] > w[i]) % 5:
            continue
        size += 1
        for pos in range(5):
            out = w[:pos] + w[pos+1:]
            require(out in outputs and out not in covered, 'Deletion collision')
            covered.add(out)
    require((size, len(covered)) == (336, 1680), 'Checksum class mismatch')
    print('Controls OK | incidences', totals, '| L=24 passes | code', size, 'covers', len(covered))


if __name__ == '__main__':
    controls()
    print('size  leave  profiles  local_matrices  survivors')
    for size in (604, 603, 602, 601):
        L = 3024 - 5 * size
        profiles, local, survivors = census(L)
        print(f'{size:4} {L:6} {profiles:9} {local:15} {survivors:10}')
        require(survivors == 0, 'Exclusion not established')
    print('PASS | 336 <= maximum code size <= 600 | fixed common anchor only')
