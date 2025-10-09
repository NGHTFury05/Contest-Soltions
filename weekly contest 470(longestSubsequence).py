class Solution(object):
    def longestSubsequence(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        Sum=0
        cnt=0
        n=len(nums)
        for i in range(n):
            Sum^=nums[i]
            if nums[i]==0:
                cnt+=1
        if cnt==n:
            return 0
        if Sum:
            return n
        return n-1
            
