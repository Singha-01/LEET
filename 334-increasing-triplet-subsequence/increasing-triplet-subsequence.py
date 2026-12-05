class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first = float('inf')
        second = float('inf')
        
        for num in nums:
            if num <= first:
                # Found a new smallest candidate for the start of a triplet
                first = num
            elif num <= second:
                # Found a number greater than 'first', update second smallest
                second = num
            else:
                # Found a number strictly greater than both 'first' and 'second'
                return True
                
        return False