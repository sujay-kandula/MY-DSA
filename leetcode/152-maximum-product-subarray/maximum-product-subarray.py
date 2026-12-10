class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        cur_prod=1
        max_prod=nums[0]
        min_prod=nums[0]
        ans=nums[0]
        for i in range(1,len(nums)):
            if nums[i]<0:
                max_prod,min_prod=min_prod,max_prod
            max_prod=max(max_prod*nums[i],nums[i])
            min_prod=min(min_prod*nums[i],nums[i])
            ans=max(max_prod,ans)
        return ans
