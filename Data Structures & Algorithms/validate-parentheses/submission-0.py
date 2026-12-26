class Solution:
    def isValid(self, s: str) -> bool:
        stk = []

        if len(s) % 2 !=0:
            return False
        
        for ch in s:
            if ch == "(" or ch == "{" or ch == "[" :
                stk.append(ch)
            elif ch == "}":
                if stk and stk[-1] == "{":
                    stk.pop()
                else:
                    return False
            elif ch == ")":
                if stk and stk[-1] == "(":
                    stk.pop()
                else:
                    return False
            elif ch == "]":
                if stk and stk[-1] == "[":
                    stk.pop()
                else:
                    return False
            else: return False
        
        if stk:
            return False
        else: 
            return True