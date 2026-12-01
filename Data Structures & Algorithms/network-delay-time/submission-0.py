class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        inf = 2**31
        adjList = {}
        mkv = [inf for _ in range(n)]
        
        for start, stop, cost in times:
            adjList.setdefault(start, []).append((cost, stop))

        hq = []
        heapq.heappush(hq, (0,k))
        mkv[k-1] = 0
        # greedy traverse the mincost path
        while hq:
            cost, node = heapq.heappop(hq)

            # go through all nodes (we set default to 0, node if we're at a sink)
            for addCost, nextNode in adjList.get(node, [(0, node)]):
                totalCost = cost+addCost
                # skip if cost is not less than current cost
                if totalCost >= mkv[nextNode-1]:
                    continue

                mkv[nextNode-1] = totalCost
                heapq.heappush(hq, (totalCost, nextNode))

        print(mkv)
        return -1 if mkv.count(inf) > 0 else max(mkv)