# stack is LIFO
class MinStack:
    def __init__(self):
        self.stack = list()

    # pushes to the top of the stack
    def push(self, val: int) -> None:
        mv = val
        if len(self.stack) > 0 and self.stack[-1][1] < val:
            mv = self.stack[-1][1]

        self.stack.append((val, mv))

    def pop(self) -> None:
        self.stack.pop()
    
    # returns the top element in a stack
    def top(self) -> int:
        return self.stack[-1][0]

    # gets the smallest element in the stack
    def getMin(self) -> int:
        return self.stack[-1][-1]
        
