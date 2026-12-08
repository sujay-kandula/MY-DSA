class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        max1=0
        for i in range(len(accounts)):
            temp=sum(accounts[i])
            if temp>max1:
                max1=temp
        return max1