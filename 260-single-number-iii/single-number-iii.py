class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        # Step 1: XOR all numbers to get a ^ b
        xor_all = 0
        for num in nums:
            xor_all ^= num
            
        # Step 2: Isolate the rightmost set bit where a and b differ
        diff_bit = xor_all & -xor_all
        
        # Step 3: Partition numbers into two groups based on diff_bit
        a = b = 0
        for num in nums:
            if num & diff_bit:
                a ^= num
            else:
                b ^= num
                
        return [a, b]