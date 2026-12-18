class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # Build cost array for each node
        costs = [math.inf] * n
        costs[src] = 0

        # Bellman-Ford - Loop through all edges k + 1 times
        # We use a copy of prices to prevent updates made during the current iteration from being used again in the same iteration (to control for # of stops)
        for i in range(k + 1):
            temp_costs = costs.copy()

            # Loop through each edge (flight)
            for src_i, dst_i, cost_i in flights:

                # If the src is infinity, then we can't relax the dst
                if costs[src_i] == math.inf:
                    continue
                
                # Else, if the edge (flight) provides cheaper path, relax dst
                if costs[src_i] + cost_i < temp_costs[dst_i]:
                    temp_costs[dst_i] = costs[src_i] + cost_i
            
            costs = temp_costs
        
        return -1 if costs[dst] == math.inf else costs[dst]

        # Time: O(E * k)
        # Space: O(V)
