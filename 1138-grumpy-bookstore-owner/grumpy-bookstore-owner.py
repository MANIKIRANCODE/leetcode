class Solution(object):
    def maxSatisfied(self, customers, grumpy, minutes):
        """
        :type customers: List[int]
        :type grumpy: List[int]
        :type minutes: int
        :rtype: int
        """
        total  = 0 
        already = 0
        for i in range(len(customers)):
            if grumpy[i]==0:
                total += customers[i]
        already = total
        total = 0
        for i in range(minutes):
            if grumpy[i] == 1:
                total += customers[i]
        maximum = total 
        for i in range(minutes,len(customers)):
            if grumpy[i] == 1:
                total += customers[i]
            if grumpy[i-minutes] == 1:
                total -= customers[i-minutes]
            maximum = max(total,maximum)
        result = maximum + already
        return result