from __future__ import annotations


def effective_branching_factor(explored_nodes: int, depth: int) -> float | None:
    if depth < 0 or explored_nodes <= 0:
        return None
    if depth == 0:
        return 0.0

    target = float(explored_nodes)

    # Resuelve por busqueda binaria: 1 + b + b^2 + ... + b^d = N.
    low, high = 1e-9, max(2.0, target)

    def geometric_sum(base: float, max_depth: int) -> float:
        total = 1.0
        power = 1.0
        for _ in range(max_depth):
            power *= base
            total += power
        return total

    for _ in range(80):
        mid = (low + high) / 2.0
        value = geometric_sum(mid, depth)
        if value < target:
            low = mid
        else:
            high = mid

    return (low + high) / 2.0
