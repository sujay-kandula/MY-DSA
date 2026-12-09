class Solution(object):
    def thirdMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s=set(nums)
        l=list(s)
        l.sort(reverse=True)
        if len(l)>=3:
            return l[2]
        return l[0]