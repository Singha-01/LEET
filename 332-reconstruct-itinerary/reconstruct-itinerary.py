from collections import defaultdict
import heapq

class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        # Build adjacency list using min-heaps to always pick the lexicographically smallest destination
        graph = defaultdict(list)
        for src, dst in tickets:
            heapq.heappush(graph[src], dst)
        
        route = []
        
        def dfs(airport: str):
            # Visit all outgoing edges in lexicographical order
            while graph[airport]:
                next_airport = heapq.heappop(graph[airport])
                dfs(next_airport)
            # Append in post-order once all outgoing edges are exhausted
            route.append(airport)
            
        dfs("JFK")
        return route[::-1]