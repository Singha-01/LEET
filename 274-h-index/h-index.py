class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        buckets = [0] * (n + 1)
        
        # Count papers in each citation bucket (cap citations > n at n)
        for c in citations:
            buckets[min(c, n)] += 1
            
        # Scan from highest possible h-index down to 0
        papers = 0
        for h in range(n, -1, -1):
            papers += buckets[h]
            if papers >= h:
                return h
                
        return 0