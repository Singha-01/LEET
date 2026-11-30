class Solution:
    def containsNearbyAlmostDuplicate(self, nums: list[int], indexDiff: int, valueDiff: int) -> bool:
        if valueDiff < 0:
            return False
            
        buckets = {}  # Maps bucket_id -> element value (at most 1 element per bucket)
        width = valueDiff + 1
        
        for i, num in enumerate(nums):
            bucket_id = num // width
            
            # 1. Check the same bucket
            if bucket_id in buckets:
                return True
            
            # 2. Check left adjacent bucket
            if (bucket_id - 1) in buckets and abs(num - buckets[bucket_id - 1]) <= valueDiff:
                return True
                
            # 3. Check right adjacent bucket
            if (bucket_id + 1) in buckets and abs(num - buckets[bucket_id + 1]) <= valueDiff:
                return True
                
            # Add current number to its bucket
            buckets[bucket_id] = num
            
            # Evict the element that falls out of the indexDiff window
            if i >= indexDiff:
                old_bucket = nums[i - indexDiff] // width
                del buckets[old_bucket]
                
        return False