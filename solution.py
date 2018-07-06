def combinations(values, k):
    """Choose k positions by growing a partial solution and undoing each choice."""
    result = []
    path = []

    def visit(start):
        if len(path) == k:
            result.append(path.copy())
            return
        needed = k - len(path)
        for i in range(start, len(values) - needed + 1):
            path.append(values[i])
            visit(i + 1)
            path.pop()

    if 0 <= k <= len(values):
        visit(0)
    return result
