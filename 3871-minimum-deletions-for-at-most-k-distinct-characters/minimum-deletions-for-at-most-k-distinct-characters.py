class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        d = {}
        minimum = float('inf')
        for i in s:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        if len(d) <= k:
            return 0
        frequency  = sorted(d.values())
        return sum(frequency[:len(d) - k])