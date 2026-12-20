"""Enumerate rooted shapes through size 12 and check the two tree maps."""

from functools import cache


LEAF = ()
REFERENCE = (1, 1, 1, 2, 3, 6, 10, 20, 36, 72, 137, 275)


def require(condition, *coordinates):
    if not condition:
        raise ValueError(coordinates)


def rooted_shapes(limit):
    shapes = [[], [LEAF]]
    for size in range(2, limit + 1):
        pool = [(weight, shape) for weight in range(1, size) for shape in shapes[weight]]

        def multisets(remaining, start):
            if remaining == 0:
                yield ()
                return
            for idx in range(start, len(pool)):
                weight, shape = pool[idx]
                if weight > remaining:
                    break
                for tail in multisets(remaining - weight, idx):
                    yield (shape,) + tail

        level = sorted(tuple(sorted(children)) for children in multisets(size - 1, 0))
        require(len(level) == len(set(level)), 'unique shapes', size)
        shapes.append(level)
    return shapes


def data(shape):
    parents, depths, children = [], [], []

    def add(node, parent, depth):
        idx = len(parents)
        parents.append(parent)
        depths.append(depth)
        children.append([])
        if idx:
            children[parent].append(idx)
        for child in node:
            add(child, idx, depth + 1)

    add(shape, 0, 0)
    return parents, depths, children


def canonical(parents):
    branches = [[] for _ in parents]
    for idx, parent in enumerate(parents[1:], 1):
        branches[parent].append(idx)
    visited = set()

    def shape(idx):
        require(idx not in visited, 'repeated vertex', idx, parents)
        visited.add(idx)
        return tuple(sorted(shape(child) for child in branches[idx]))

    result = shape(0)
    require(len(visited) == len(parents), 'disconnected vertices', parents)
    return result


def forward(tree):
    parents, depths, _ = data(tree)
    return canonical([parents[parent] if depth % 2 == 0 and depth else parent
                      for parent, depth in zip(parents, depths)])


def inverse(tree, last=False):
    parents, _, children = data(tree)
    for idx, row in enumerate(children):
        if row:
            leaf_children = [child for child in row if not children[child]]
            require(leaf_children, 'missing marker', idx, tree)
            marker = leaf_children[-1 if last else 0]
            for child in row:
                if child != marker:
                    parents[child] = marker
    return canonical(parents)


@cache
def leaf_child(tree):
    return not tree or (LEAF in tree and all(leaf_child(child) for child in tree))


@cache
def local_coprimality(tree):
    if not tree:
        return True
    common_prime_indices = set(tree[0])
    for child in tree[1:]:
        common_prime_indices.intersection_update(child)
    return not common_prime_indices and all(local_coprimality(child) for child in tree)


def stem(tree, k):
    for _ in range(k - 1):
        if not tree:
            return True
        if len(tree) != 1:
            return False
        tree = tree[0]
    return all(stem(t, k) for t in tree)


def fan(tree, k):
    return (not any(tree) or tree.count(LEAF) >= k - 1) and all(fan(t, k) for t in tree)


def flatten(tree, k):
    for j in range(k - 1):
        if not tree:
            return (LEAF,) * j
        tree = tree[0]
    return (LEAF,) * (k - 1) + tuple(sorted(flatten(t, k) for t in tree))


def expand(tree, k):
    j = min(k - 1, len(tree))
    tree = tuple(sorted(expand(t, k) for t in tree[j:]))
    for _ in range(j):
        tree = (tree,)
    return tree


def rigid(tree):
    return len(set(tree)) == len(tree) and all(rigid(t) for t in tree)


def shifts(levels):
    for n, level in enumerate(levels[1:], 1):
        row = []
        for k in range(1, n + 1):
            left = {t for t in level if stem(t, k)}
            right = {t for t in level if fan(t, k)}
            require({flatten(t, k) for t in left} == right, n, k)
            require(all(expand(flatten(t, k), k) == t for t in left), n, k)
            require(all(flatten(expand(t, k), k) == t for t in right), n, k)
            if k == 2:
                require(all(flatten(t, k) == forward(t) for t in left), n)
                require(sum(map(rigid, left)) == (1,1,1,1,2,2,4,6,10,17,29,51)[n-1], n)
            row.append(len(left))
        print('Shift counts for size', n, row)


@cache
def paths(n):
    if n == 0:
        return (('', 0),)
    return tuple(('U'+a+'D'+b, h+1) for i in range(n)
                 for a, h in paths(i) for b, j in paths(n-1-i) if h+1 >= j)


def main():
    print('n  all-shapes  literal-planted  normalized  leaf-child  A007562')
    levels = rooted_shapes(len(REFERENCE))
    for size, shapes in enumerate(levels[1:], 1):
        parity, target = set(), set()
        for shape in shapes:
            _, depths, children = data(shape)
            if all(depth % 2 or len(row) <= 1 for depth, row in zip(depths, children)):
                parity.add(shape)
            if leaf_child(shape):
                target.add(shape)
            require(leaf_child(shape) == local_coprimality(shape), 'local gcd', size, shape)

        for shape in parity:
            image = forward(shape)
            require(image in target and inverse(image) == shape, 'inverse after forward', size, shape)
        for shape in target:
            preimage = inverse(shape)
            require(preimage in parity and forward(preimage) == shape, 'forward after inverse', size, shape)
            require(inverse(shape, last=True) == preimage, 'first or last marker', size, shape)
        literal = sum(len(shape) == 1 for shape in parity)
        reference = REFERENCE[size - 1]
        require(len(parity) == len(target) == reference, 'OEIS reference', size)
        require(literal == (reference if size >= 2 else 0), 'literal count', size)
        print(f'{size:2d}  {len(shapes):10d}  {literal:15d}  {len(parity):10d}  {len(target):10d}  {reference:7d}')
    print('Both inverse laws and the local gcd criterion hold on every enumerated shape.')
    shifts(levels)
    counts = [sum('DUD' not in w for w, _ in paths(n)) for n in range(1, 12)]
    print('DUD avoidance at semilengths 1 through 11', counts)
    require(counts == list(REFERENCE[:10]) + [136], counts)


if __name__ == '__main__':
    main()
