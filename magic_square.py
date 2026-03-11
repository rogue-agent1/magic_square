#!/usr/bin/env python3
"""Magic square — generate and verify magic squares."""
import sys
def odd_magic(n):
    sq = [[0]*n for _ in range(n)]
    i, j = 0, n//2
    for num in range(1, n*n+1):
        sq[i][j] = num
        ni, nj = (i-1) % n, (j+1) % n
        if sq[ni][nj]: ni, nj = (i+1) % n, j
        i, j = ni, nj
    return sq
def verify(sq):
    n = len(sq); magic = n*(n*n+1)//2
    rows = all(sum(r) == magic for r in sq)
    cols = all(sum(sq[i][j] for i in range(n)) == magic for j in range(n))
    d1 = sum(sq[i][i] for i in range(n)) == magic
    d2 = sum(sq[i][n-1-i] for i in range(n)) == magic
    return rows and cols and d1 and d2, magic
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    if n % 2 == 0: n += 1
    sq = odd_magic(n)
    valid, magic = verify(sq)
    print(f"{n}×{n} Magic Square (constant={magic}):")
    for row in sq: print("  " + " ".join(f"{x:3d}" for x in row))
    print(f"Valid: {valid}")
