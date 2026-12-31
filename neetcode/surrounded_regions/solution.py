#
# Neetcode
# 101. Surrounded Regions
# Python Solution
#


class Solution:
    def solve(self, board: list[list[str]]) -> None:
        # list regions
        region = [[-1] * len(board[0]) for _ in range(len(board))]

        # mark 'O' regions with DFS
        def dfs_mark(i: int, j: int, r: int):
            if board[i][j] != "O":
                # skip not a O
                return

            if region[i][j] == -1:
                # mark region
                region[i][j] = r

                # mark region in adajacent positions
                for ox, oy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    x = i + ox
                    y = j + oy
                    if 0 <= x < len(board) and 0 <= y < len(board[0]):
                        dfs_mark(x, y, r)

        # iterate edges and mark out edge registers
        # iterate vertical edges
        for i in range(len(board)):
            for j in [0, len(board[0]) - 1]:
                dfs_mark(i, j, i * len(board[0]) + j)

        # iterate horizontal edges
        for i in [0, len(board) - 1]:
            for j in range(len(board[0])):
                dfs_mark(i, j, i * len(board[0]) + j)

        # flip all unmarked regions to X
        for i in range(len(board)):
            for j in range(len(board[0])):
                if region[i][j] == -1:
                    board[i][j] = "X"
