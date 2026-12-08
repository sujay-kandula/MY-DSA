class Solution(object):
    def findNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count1=0
        for i in range(len(nums)):
            num=len(str(nums[i]))
            if num%2==0:
                count1+=1
        return count1