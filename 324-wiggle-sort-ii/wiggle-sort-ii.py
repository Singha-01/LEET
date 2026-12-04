class Solution:
    def wiggleSort(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        sorted_nums = sorted(nums)
        mid = (len(nums) + 1) // 2
        
        # Assign smaller half (reversed) to even indices, larger half (reversed) to odd indices
        nums[::2] = sorted_nums[:mid][::-1]
        nums[1::2] = sorted_nums[mid:][::-1]