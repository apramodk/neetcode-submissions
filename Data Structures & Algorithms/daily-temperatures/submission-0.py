class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ret = [0 for _ in range(len(temperatures))]
        stk = [0]

        for i in range(1,len(temperatures)):
            
            while len(stk) > 0  and temperatures[stk[-1]] < temperatures[i]:
                val = stk.pop()
                ret[val] = i - val
            stk.append(i)


        return ret