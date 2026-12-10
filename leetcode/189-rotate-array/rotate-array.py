class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        k=k%len(nums)
        l=0
        r=len(nums)-k-1
        l1=len(nums)-k
        r1=len(nums)-1
        while l<r:
            nums[l],nums[r]=nums[r],nums[l]
            l+=1
            r-=1
        while l1<r1:
            nums[l1],nums[r1]=nums[r1],nums[l1]
            l1+=1
            r1-=1
        l2=0
        r2=len(nums)-1
        while l2<r2:
            nums[l2],nums[r2]=nums[r2],nums[l2]
            l2+=1
            r2-=1
        