class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nmap = {}
        kfq = []

        for num in nums:
            nmap[num] = nmap.get(num, 0) + 1

        for key in nmap:
            heapq.heappush(kfq, (nmap[key], key))

        ret = []
        while kfq:
            _, val = heapq.heappop(kfq)

            if len(kfq) < k:
                ret.append(val)

        return ret