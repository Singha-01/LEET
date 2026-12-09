from bisect import bisect_left

class Solution:
    def maxSumSubmatrix(self, matrix: list[list[int]], k: int) -> int:
        m, n = len(matrix), len(matrix[0])
        if m > n:
            matrix = [list(col) for col in zip(*matrix)]
            m, n = n, m
            
        ans = float('-inf')
        
        for top in range(m):
            col_sums = [0] * n
            for bottom in range(top, m):
                for c in range(n):
                    col_sums[c] += matrix[bottom][c]
                
                curr_sum = 0
                max_kadane = float('-inf')
                for x in col_sums:
                    curr_sum = max(x, curr_sum + x)
                    max_kadane = max(max_kadane, curr_sum)
                    if max_kadane == k:
                        return k
                if max_kadane < k:
                    ans = max(ans, max_kadane)
                    continue
                
                prefix = 0
                sorted_prefixes = [0]
                for x in col_sums:
                    prefix += x
                    idx = bisect_left(sorted_prefixes, prefix - k)
                    if idx < len(sorted_prefixes):
                        ans = max(ans, prefix - sorted_prefixes[idx])
                        if ans == k:
                            return k
                    ins_idx = bisect_left(sorted_prefixes, prefix)
                    sorted_prefixes.insert(ins_idx, prefix)
                    
        return ans