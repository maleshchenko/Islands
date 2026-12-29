# Islands

Counts connected groups of `1` cells in a binary grid.
Cells connect horizontally or vertically; diagonals do not.

## Run

```bash
python3 islands.py
```

Enter the row and column counts, then each grid row:

```text
3 3
1 1 0
0 1 0
0 0 1
```

This grid has `2` islands.

## Algorithm

The program uses iterative depth-first traversal over a flat `bytearray`.
Visited land is changed to `0`, so each cell is processed once.

- Time: `O(M × N)`
- Extra space: `O(M × N)` in the worst case

## Example

<img width="745" height="366" alt="Screenshot 2026-12-29 at 3 41 47 PM" src="https://github.com/user-attachments/assets/e8f42f3f-c91f-4b9f-af84-13aad579c86f" />

