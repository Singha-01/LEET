class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0
            
        rows, cols = len(matrix), len(matrix[0])
        dp = [0] * (cols + 1)
        max_side = 0
        prev = 0  # Tracks dp[r - 1][c - 1] (top-left diagonal)
        
        for r in range(1, rows + 1):
            for c in range(1, cols + 1):
                temp = dp[c]  # Save current dp[c] before overwriting (becomes next cell's top-left)
                if matrix[r - 1][c - 1] == "1":
                    dp[c] = 1 + min(dp[c], dp[c - 1], prev)
                    max_side = max(max_side, dp[c])
                else:
                    dp[c] = 0
                prev = temp
                
        return max_side * max_side