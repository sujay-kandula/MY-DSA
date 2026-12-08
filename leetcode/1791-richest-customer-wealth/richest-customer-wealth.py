class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        max1=0
        for i in range(len(accounts)):
            temp=sum(accounts[i])
            max1=max(temp,max1)
        return max1