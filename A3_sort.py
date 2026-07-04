#!/usr/bin/env python3
import sys

def read_lines(filename):
    if filename is None:
        return sys.stdin.readlines()
    try:
        with open(filename, "r") as f:
            return f.readlines()
    except OSError:
        print(f"Error: cannot open file '{filename}'", file=sys.stderr)
        sys.exit(1)

def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else None
    lines = read_lines(filename)

    keys = []
    for line in lines:
        first = line.strip().split()[0] if line.strip() else ""
        keys.append(first)

    numeric = all(is_number(k) for k in keys if k != "")

    if numeric:
        sorted_lines = sorted(lines, key=lambda x: float(x.strip().split()[0]))
    else:
        sorted_lines = sorted(lines, key=lambda x: x.strip().split()[0])

    for line in sorted_lines:
        print(line, end="")

if __name__ == "__main__":
    main()
