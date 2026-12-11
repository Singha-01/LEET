class Solution:
    def largestDivisibleSubset(self, nums: list[int]) -> list[int]:
        if not nums:
            return []
        
        nums.sort()
        n = len(nums)
        
        # dp[i] stores the size of the largest divisible subset ending at nums[i]
        dp = [1] * n
        # prev[i] stores the previous index in the subset for reconstruction
        prev = [-1] * n
        
        max_idx = 0
        
        for i in range(1, n):
            for j in range(i):
                if nums[i] % nums[j] == 0 and dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
                    prev[i] = j
            
            if dp[i] > dp[max_idx]:
                max_idx = i
                
        # Reconstruct the subset backwards from max_idx
        result = []
        curr = max_idx
        while curr != -1:
            result.append(nums[curr])
            curr = prev[curr]
            
        return result[::-1]