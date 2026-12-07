class NumArray(object):

    def __init__(self, nums):
        """
        :type nums: List[int]
        """
        self.nums = nums
       
        self.prefix =  [0]
        for num in self.nums:
            self.prefix.append(self.prefix[-1] + num)
 
    def sumRange(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: int
        """
        
        
        result = self.prefix[right+1] - self.prefix[left]
        return result
        
    


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)