class Solution(object):
    def buildArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        news=[0]*len(nums)
        for i in range(len(nums)):
            news[i]=nums[nums[i]]
        return news