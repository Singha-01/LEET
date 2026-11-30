from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq = deque()  # Stores indices; nums[dq[0]] is always the current window's max
        result = []
        
        for i, num in enumerate(nums):
            # 1. Remove indices that have fallen out of the left side of the window
            if dq and dq[0] <= i - k:
                dq.popleft()
                
            # 2. Remove indices of elements smaller than or equal to the current element
            while dq and nums[dq[-1]] <= num:
                dq.pop()
                
            # 3. Add current index
            dq.append(i)
            
            # 4. Once we've reached size k, append the front element's value to result
            if i >= k - 1:
                result.append(nums[dq[0]])
                
        return result