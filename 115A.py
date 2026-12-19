"""Maximum depth of a management forest (Codeforces 115A)."""

import sys


def maximum_depth(managers):
    """Managers are one-based employee IDs, with -1 for each root."""
    children = [[] for _ in managers]
    stack = []
    for employee, manager in enumerate(managers):
        if manager == -1:
            stack.append((employee, 1))
        else:
            children[manager - 1].append(employee)

    answer = 0
    while stack:
        node, depth = stack.pop()
        answer = max(answer, depth)
        stack.extend((child, depth + 1) for child in children[node])
    return answer


if __name__ == "__main__":
    n = int(sys.stdin.readline())
    print(maximum_depth([int(sys.stdin.readline()) for _ in range(n)]))
