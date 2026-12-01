class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ret = []
        nmap = Counter(nums)
        hq = [(count, val) for val, count in nmap.items()]
        heapq.heapify(hq)

        while hq:
            _, val = heapq.heappop(hq)
            if len(hq) < k:
                ret.append(val)

        return ret