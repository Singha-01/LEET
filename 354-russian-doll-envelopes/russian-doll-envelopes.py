from bisect import bisect_left

class Solution:
    def maxEnvelopes(self, envelopes: list[list[int]]) -> int:
        # Sort width ascending, and height descending for ties
        envelopes.sort(key=lambda x: (x[0], -x[1]))
        
        # Find the Longest Increasing Subsequence (LIS) of heights
        tails = []
        for _, h in envelopes:
            idx = bisect_left(tails, h)
            if idx == len(tails):
                tails.append(h)
            else:
                tails[idx] = h
                
        return len(tails)