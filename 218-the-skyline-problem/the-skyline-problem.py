import heapq

class Solution:
    def getSkyline(self, buildings: list[list[int]]) -> list[list[int]]:
        # 1. Create events:
        # Left edge: (x, -height, right) -> negative height for max-heap & tie-breaking
        # Right edge: (x, 0, 0) -> 0 height signals an end event
        events = []
        for left, right, height in buildings:
            events.append((left, -height, right))
            events.append((right, 0, 0))
            
        # 2. Sort events by x-coordinate, then by height
        # Tie-breaking rules handled automatically:
        # - Start before end at same x (since -height < 0)
        # - Taller start before shorter start at same x (since -15 < -10)
        events.sort()
        
        # 3. Result list and Max-Heap initialized with ground level (height 0, ends at infinity)
        res = [[0, 0]]
        live_buildings = [(0, float('inf'))]
        
        for x, neg_h, r in events:
            # Pop buildings that have already ended before or at current x
            while live_buildings[0][1] <= x:
                heapq.heappop(live_buildings)
                
            # If it's a start event, add the building to the heap
            if neg_h != 0:
                heapq.heappush(live_buildings, (neg_h, r))
                
            # Current tallest active building
            curr_max_h = -live_buildings[0][0]
            
            # Only record a key point if the maximum height changed
            if res[-1][1] != curr_max_h:
                res.append([x, curr_max_h])
                
        # Skip the initial dummy ground point [0, 0]
        return res[1:]