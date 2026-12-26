class MinStack:

    def __init__(self):
        self.stack = []
        self.min = []

    def push(self, value: int) -> None:
        
        if not self.stack:
            self.stack.append(value)
            self.min.append(self.stack[-1])
        elif value <= self.min[-1]:
            self.stack.append(value)
            self.min.append(self.stack[-1])
        else:
            self.stack.append(value)

    def pop(self) -> None:
        if self.stack[-1] == self.min[-1]:
            self.stack.pop()
            self.min.pop()
        else:
            self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
        
