class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
      
        average  =0 
         
        for i in range(k):
            average += nums[i] 
        max_average = average /float( k)
        for i in range(k,len(nums)):
            average += nums[i]
            average -= nums[i-k]
            max_avg = average/float(k)
            max_average = max(max_average,max_avg)

        return max_average   