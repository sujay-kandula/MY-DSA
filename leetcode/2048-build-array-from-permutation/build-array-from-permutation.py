class Solution(object):
    def buildArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        news=[]
        for i in range(len(nums)):
            news.append(nums[nums[i]])
        return news