class Solution:
    def countRangeSum(self, nums: list[int], lower: int, upper: int) -> int:
        # Build prefix sums array
        prefix = [0]
        for x in nums:
            prefix.append(prefix[-1] + x)

        def merge_sort(lo: int, hi: int) -> int:
            if hi - lo <= 1:
                return 0
            
            mid = (lo + hi) // 2
            count = merge_sort(lo, mid) + merge_sort(mid, hi)
            
            # Two pointers to count valid ranges across left [lo, mid) and right [mid, hi)
            j = k = mid
            for left_val in prefix[lo:mid]:
                while j < hi and prefix[j] - left_val < lower:
                    j += 1
                while k < hi and prefix[k] - left_val <= upper:
                    k += 1
                count += k - j
            
            # Merge the two sorted halves
            prefix[lo:hi] = sorted(prefix[lo:hi])
            return count

        return merge_sort(0, len(prefix)) 