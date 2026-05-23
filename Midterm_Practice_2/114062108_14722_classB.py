def solve(n, d, grid):
    """
    This is the explanation of the template code

    We've read the input for you.

    this function will take in 2 parameters:
        - n:
            a integer representing the size of the grid
        - d:
            a integer representing the starting direction
        - grid:
            a 'nxn' grid filled with integers
            a.k.a, for any grid[i][j] is int

    you need to return a string that satisfies the problem's requirement.

    Feel free to delete this explanation after reading it.
    """

    ans = ""

    # your code here
    x, y = 0, 0
    h = 0
    for _ in range(n**2):
        i = -1 if d == 0 else 1
        #print("x, y = %d, %d ->" % (x, y), end=" ")
        #print(grid[x][y])
        ans = ans + str(grid[x][y])
        if d == 0 and y != 0 and x != n-1:
            x -= i; y += i
        elif d == 1 and x != 0 and y != n-1:
            x -= i; y += i
        else:
            if (x, y) == (n-1, 0) or (x, y) == (0, n-1):
                h = 1
            if h == 0:
                if d == 0:
                    x += 1; d = 1
                else:
                    y += 1; d = 0
            else:
                if d == 0:
                    y += 1; d = 1
                else:
                    x += 1; d = 0
    
    
    return ans

_n, _d = map(int, input().split())

_grid = []
for _ in range(_n):
    _row = []
    for num in input().split():
        _row.append(int(num))
    _grid.append(_row)

print(solve(_n, _d, _grid))
