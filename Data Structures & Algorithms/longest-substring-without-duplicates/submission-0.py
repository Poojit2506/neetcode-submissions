class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = []
        visited = set()
        counter = 0
        left = 0

        for i in range(len(s)):
            if s[i] not in visited:
                visited.add(s[i])
                counter+=1

            else:
                longest.append(counter)
                while s[i] in visited:
                    visited.remove(s[left])
                    left+=1
                    counter-=1
                visited.add(s[i])
                counter += 1
                
        longest.append(counter)
        return max(longest)
            