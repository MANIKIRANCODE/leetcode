class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        """
        :type arr: List[int]
        :type k: int
        :type threshold: int
        :rtype: int
        """
        count = 0 
        average = 0
        for  i in range(k):
            average += arr[i]
        if average/k >= threshold:
            count += 1
        for i in range(k,len(arr)):
            average += arr[i]
            average -= arr[i-k]
            if average / k >= threshold:
                count += 1
        return count