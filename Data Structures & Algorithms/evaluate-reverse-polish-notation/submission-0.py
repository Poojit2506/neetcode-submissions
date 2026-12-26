class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        calculate = 0
        for token in tokens:
            if token == "+" :
                calculate = stack[-2] + stack[-1]
                stack.pop()
                stack.pop()
                stack.append(calculate)
            elif token == "*" : 
                calculate = stack[-2] * stack[-1]
                stack.pop()
                stack.pop()
                stack.append(calculate)
            elif token == "-"  :
                calculate = stack[-2] - stack[-1]
                stack.pop()
                stack.pop()
                stack.append(calculate)
            elif token == "/" :
                calculate = int(stack[-2] / stack[-1])
                stack.pop()
                stack.pop()
                stack.append(calculate)
            else:
                stack.append(int(token))
            
        return stack[0] 