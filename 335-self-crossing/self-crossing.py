class Solution:
    def isSelfCrossing(self, distance: list[int]) -> bool:
        d = distance
        for i in range(3, len(d)):
            # Case 1: Current line crosses the line 3 steps ago
            if d[i] >= d[i - 2] and d[i - 1] <= d[i - 3]:
                return True
            
            # Case 2: Current line overlaps the line 4 steps ago
            if i >= 4 and d[i - 1] == d[i - 3] and d[i] + d[i - 4] >= d[i - 2]:
                return True
            
            # Case 3: Current line crosses the line 5 steps ago
            if (i >= 5 and d[i - 2] >= d[i - 4] and d[i - 1] <= d[i - 3] and 
                d[i - 1] + d[i - 5] >= d[i - 3] and d[i] + d[i - 4] >= d[i - 2]):
                return True
                
        return False