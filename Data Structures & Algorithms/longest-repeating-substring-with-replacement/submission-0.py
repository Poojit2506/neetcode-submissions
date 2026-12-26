class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        dict1 = {}
        left = 0
        best = 0
        for right in range(len(s)):
            if s[right] not in dict1:
                dict1[s[right]]=1
            else:
                dict1[s[right]]+=1

            while (right - left + 1) - max(dict1.values()) > k:
                dict1[s[left]] -= 1
                left += 1

            best = max(best, right - left + 1)

        return best
