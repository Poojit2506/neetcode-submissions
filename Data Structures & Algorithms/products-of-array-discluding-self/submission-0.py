class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        final = [1]*len(nums)
        bag = 1
        for i in range(len(nums)):
            final[i]=bag
            bag = bag * nums[i]
        
        bag = 1
        for i in range(len(nums)-1, -1, -1):
            final[i]= final[i]*bag
            bag = bag * nums[i]
        
        return final