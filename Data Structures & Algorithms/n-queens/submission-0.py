class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        boards = []
        cur_board = [""] * n
        self.n_queens_helper(n, 0, set(), set(), set(), cur_board, boards)
        return boards

    def n_queens_helper(self, n, cur_y, placed_x, neg_diag, pos_diag, cur_board, boards):
        # Placed a queen in every row 0..n-1
        if cur_y == n:
            boards.append(cur_board.copy())
            return

        for cur_x in range(n):
            if (cur_x not in placed_x
                and (cur_y - cur_x) not in neg_diag
                and (cur_y + cur_x) not in pos_diag):
                # Choose
                placed_x.add(cur_x)
                neg_diag.add(cur_y - cur_x)
                pos_diag.add(cur_y + cur_x)
                cur_board[cur_y] = "." * cur_x + "Q" + "." * (n - cur_x - 1)

                # Explore next row
                self.n_queens_helper(n, cur_y + 1, placed_x, neg_diag, pos_diag, cur_board, boards)

                # Backtrack
                cur_board[cur_y] = ""
                placed_x.remove(cur_x)
                neg_diag.remove(cur_y - cur_x)
                pos_diag.remove(cur_y + cur_x)



    # queen is valid if in a row and col by itself
    # cannot place a queen if there is another queen in the same row or col