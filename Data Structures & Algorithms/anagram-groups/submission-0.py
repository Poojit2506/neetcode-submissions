class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        checker = {}
        for i in strs:
            sorted_text = "".join(sorted(i))
            if sorted_text not in checker:
                checker[sorted_text] = [i]
            else:
                checker[sorted_text].append(i)

        return list(checker.values())