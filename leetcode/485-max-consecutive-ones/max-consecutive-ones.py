class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count1=0
        max1=0
        for i in range(len(nums)):
            if nums[i]==1:
                count1+=1
                if count1>max1:
                    max1=count1
            else:
                count1=0
        return max1