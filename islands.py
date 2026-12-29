def count_islands(grid, m, n):
    """Count connected groups of 1s in an m-by-n flat grid."""
    islands = 0
    total = m * n

    # A flat bytearray keeps row/column indexing cheap and lets each land
    # cell be changed to 0 as soon as it is visited.
    for start in range(total):
        if not grid[start]:
            continue

        islands += 1
        grid[start] = 0
        stack = [start]
        append = stack.append
        pop = stack.pop

        while stack:
            i = pop()
            r, c = divmod(i, n)

            # Direct checks avoid allocating a neighbor tuple for every
            # visited cell. Marking on append prevents duplicate stack entries.
            if r > 0:
                j = i - n
                if grid[j]:
                    grid[j] = 0
                    append(j)
            if r < m - 1:
                j = i + n
                if grid[j]:
                    grid[j] = 0
                    append(j)
            if c > 0:
                j = i - 1
                if grid[j]:
                    grid[j] = 0
                    append(j)
            if c < n - 1:
                j = i + 1
                if grid[j]:
                    grid[j] = 0
                    append(j)

    return islands


def read_size():
    """Read and validate positive row and column counts."""
    print("Enter M (rows) and N (columns), for example: 3 3")
    while True:
        parts = input().split()
        if len(parts) == 2 and all(p.isdecimal() and int(p) > 0 for p in parts):
            return int(parts[0]), int(parts[1])
        print("Enter two positive whole numbers. Try again:")


def read_grid(m, n):
    """Read a validated m-by-n grid into a flat bytearray."""
    print(f"Enter {m} rows of {n} values (0 or 1), separated by spaces:")
    grid = bytearray()

    for row_number in range(1, m + 1):
        while True:
            row = input().split()
            if len(row) == n and all(value in ("0", "1") for value in row):
                break
            print(f"Row {row_number} needs exactly {n} values (0 or 1). Try again:")
        # bool is stored as 0 or 1 in bytearray, keeping the grid compact.
        grid.extend(value == "1" for value in row)

    return grid


def main():
    """Read the grid and print the number of connected island groups."""
    m, n = read_size()
    grid = read_grid(m, n)
    print("Number of islands:", count_islands(grid, m, n))


if __name__ == "__main__":
    main()