class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = list()
        op = {
                "+": lambda x,y :x+y, 
                "-": lambda x,y: x-y, 
                "*": lambda x,y: x*y, 
                "/": lambda x,y: int(x/y),
            }

        for token in tokens:
            if token in op:
                y = stack.pop()
                x = stack.pop()
                stack.append(op[token](x,y))
                # print(x, token, y)
            else:
                stack.append(int(token))
            # print(stack)

        return stack[0]