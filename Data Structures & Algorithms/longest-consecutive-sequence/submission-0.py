class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        # ==========================================
        # Approach 1: My original O(n log n) logic
        # ==========================================
        """
        seen = sorted(set(nums))
        counter = []
        count = 1

        for i in range(len(seen) - 1):
            if seen[i] + 1 == seen[i + 1]:
                count += 1
            else:
                counter.append(count)
                count = 1

        counter.append(count)
        return max(counter)
        """

        # ==========================================
        # Approach 2: Optimal O(n) Set logic
        # ==========================================
        seen = set(nums)
        counter = []

        for i in seen:
            # Only start counting if 'i' is the beginning of a streak
            if (i - 1) not in seen:
                count = 1
                while (i + count) in seen:
                    count += 1
                counter.append(count)

        return max(counter)