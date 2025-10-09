class Solution(object):
    def alternatingSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        Sum=0
        for i in range(len(nums)):
            if i%2==0:
                Sum+=nums[i]
            else:
                Sum-=nums[i]
        return Sum
        
