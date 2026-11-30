class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        cand1 = cand2 = None
        count1 = count2 = 0
        
        # Pass 1: Find up to two potential candidates
        for num in nums:
            if num == cand1:
                count1 += 1
            elif num == cand2:
                count2 += 1
            elif count1 == 0:
                cand1, count1 = num, 1
            elif count2 == 0:
                cand2, count2 = num, 1
            else:
                count1 -= 1
                count2 -= 1
                
        # Pass 2: Verify actual frequencies exceed floor(n / 3)
        result = []
        threshold = len(nums) // 3
        for c in (cand1, cand2):
            if c is not None and nums.count(c) > threshold:
                result.append(c)
                
        return result