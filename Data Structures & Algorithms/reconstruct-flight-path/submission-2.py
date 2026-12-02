class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # so given a list of tickets, inbound -> outbound, we wanna return a
        # list that shows the order in which flights were taken
        # it is guaranteed that we will always start from JFK, and there exists atleast 1 valid flight path
        # key = from, val = (visited, dest list)
        adj = {}
        tickets.sort(reverse = True)
        for src, dst in tickets:
            adj.setdefault(src, []).append(dst)

        res = []
        def dfs(src):
            while adj.get(src, []):
                dst = adj[src].pop()
                dfs(dst)
            res.append(src)
        
        dfs("JFK")
        return res[::-1]



        """
        this example points to a queue
        jfk: sea, hou
        hou: jfk
        sea: jfk
        
        jfk -> hou
        jfk: sea
        hou: jfk
        sea: jfk

        jfk -> hou -> jfk 
        jfk: sea
        hou:
        sea: jfk

        jfk -> hou -> jfk -> sea
        jfk:
        hou:
        sea: jfk

        but what if we have a return to a visited, airport, then we should guarantee that we go to the other airports first

        jfk: sea, hou
        hou: jfk, buf
        sea: jfk
        buf: hou

        here when we go to houston, we should go to buf first, before going back to jfk

        so maybe we use a heapq, where we try to guarantee, that visited nodes will always be the last node we traverse
        """


