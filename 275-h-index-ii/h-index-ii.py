class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        left, right = 0, n - 1
        
        while left <= right:
            mid = left + (right - left) // 2
            papers = n - mid  # Number of papers with at least citations[mid] citations
            
            if citations[mid] == papers:
                return papers
            elif citations[mid] < papers:
                left = mid + 1
            else:
                right = mid - 1
                
        return n - left