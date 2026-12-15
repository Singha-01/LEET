class Solution:
    def isRectangleCover(self, rectangles: list[list[int]]) -> bool:
        min_x = min_y = float('inf')
        max_x = max_y = float('-inf')
        
        total_area = 0
        corners = set()
        
        for x1, y1, x2, y2 in rectangles:
            # Update the outer bounding box coordinates
            min_x = min(min_x, x1)
            min_y = min(min_y, y1)
            max_x = max(max_x, x2)
            max_y = max(max_y, y2)
            
            # Accumulate area
            total_area += (x2 - x1) * (y2 - y1)
            
            # Toggle the 4 corners of the current rectangle
            for corner in ((x1, y1), (x1, y2), (x2, y1), (x2, y2)):
                if corner in corners:
                    corners.remove(corner)
                else:
                    corners.add(corner)
                    
        # 1. Check if total area matches the bounding box area
        expected_area = (max_x - min_x) * (max_y - min_y)
        if total_area != expected_area:
            return False
            
        # 2. Check if the only remaining corners are the 4 bounding corners
        expected_corners = {
            (min_x, min_y),
            (min_x, max_y),
            (max_x, min_y),
            (max_x, max_y)
        }
        return corners == expected_corners