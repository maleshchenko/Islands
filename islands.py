def count_islands(grid, m, n):
    islands = 0

    for start in range(m * n):
        if not grid[start]:
            continue

        islands += 1
        grid[start] = 0
        stack = [start]

        while stack:
            i = stack.pop()
            r, c = divmod(i, n)

            for j, inside in (
                (i - n, r > 0),      # up
                (i + n, r < m - 1),  # down
                (i - 1, c > 0),      # left
                (i + 1, c < n - 1),  # right
            ):
                if inside and grid[j]:
                    grid[j] = 0
                    stack.append(j)

    return islands


def read_size():
    print("Enter M (rows) and N (columns), for example: 3 3")
    while True:
        parts = input().split()
        if len(parts) == 2 and all(p.isdecimal() and int(p) > 0 for p in parts):
            return int(parts[0]), int(parts[1])
        print("Enter two positive whole numbers. Try again:")


def read_grid(m, n):
    print(f"Enter {m} rows of {n} values (0 or 1), separated by spaces:")
    grid = bytearray()

    for row_number in range(1, m + 1):
        while True:
            row = input().split()
            if len(row) == n and all(value in ("0", "1") for value in row):
                break
            print(f"Row {row_number} needs exactly {n} values (0 or 1). Try again:")
        grid.extend(value == "1" for value in row)

    return grid


def main():
    m, n = read_size()
    grid = read_grid(m, n)
    print("Number of islands:", count_islands(grid, m, n))


if __name__ == "__main__":
    main()