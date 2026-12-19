# Algorithms in Python

**Learning & Practice** · One solved problem with tests

## [115A · Party](https://codeforces.com/problemset/problem/115/A)

The problem asks for the smallest number of groups such that no employee
is grouped with a direct or indirect manager. A company can have multiple
top-level managers, so the input describes a forest.

My [solution](115A.py) builds a list of reports for each employee and
traverses the forest depth-first with an explicit stack. An employee with
no manager starts at depth one.

```text
1       4     depth 1
└── 2   └── 5 depth 2
    └── 3     depth 3
```

The longest chain needs three distinct groups in this example. Grouping
employees by depth attains that bound, since a manager always has smaller
depth than a report. Every employee is visited once, so time and space
are both O(n). The implementation assumes valid contest input.

## Run

Use Python 3.11+ with no third-party packages. Each manager is a one-based
employee ID or −1. The first line is the employee count.

```bash
printf '5\n-1\n1\n2\n-1\n4\n' | python3 115A.py
# 3
python3 -m unittest -v
```

[test_115a.py](test_115a.py) checks the command-line interface, including
a chain of 2,000 employees and a manager listed after a report. The initial
recursive implementation remains in Git history.
