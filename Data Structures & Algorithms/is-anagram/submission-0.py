class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dict1 = {}
        dict2 = {}

        for key in s:
            if key not in dict1:
                dict1[key] = 1
            else:
                dict1[key]+=1
        
        for key in t:
            if key not in dict2:
                dict2[key] = 1
            else:
                dict2[key]+=1

        return dict1 == dict2