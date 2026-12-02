class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        balloons = [1] + nums + [1]
        n = len(balloons)
        dp = [[0] * n for _ in range(n)]
        
        for length in range(2, n):
            for left in range(n - length):
                right = left + length
                for k in range(left + 1, right):
                    coins = (
                        balloons[left] * balloons[k] * balloons[right]
                        + dp[left][k]
                        + dp[k][right]
                    )
                    if coins > dp[left][right]:
                        dp[left][right] = coins
                        
        return dp[0][n - 1]