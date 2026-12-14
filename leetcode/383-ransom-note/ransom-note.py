class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        d1 = {}
        d2 = {}
        for i in ransomNote:
            if i in d1:
                d1[i] += 1
            else:
                d1[i] = 1
        for i in magazine:
            if i in d2:
                d2[i] += 1
            else:
                d2[i] = 1
        count = 0
        for i in d1:
            if i in d2 and d1[i] <= d2[i]:
                count += 1
        if count == len(d1):
            return True
        return False
