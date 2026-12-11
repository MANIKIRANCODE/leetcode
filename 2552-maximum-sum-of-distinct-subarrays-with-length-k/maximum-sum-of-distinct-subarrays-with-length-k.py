class Solution(object):
    def maximumSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        seen = {}
        sum = 0
        for i in range(k):
            if nums[i] in seen:
                seen[nums[i]] += 1
            else:
                seen[nums[i]] = 1
            sum += nums[i]
        maximum = 0
        if len(seen) == k:
            maximum = sum

        for i in range(k,len(nums)) :
            if nums[i] in seen:
                seen[nums[i]] += 1
            else:
                seen[nums[i]] = 1
            sum += nums[i]
            sum -= nums[i-k]
            seen[nums[i-k]] -= 1

            if seen[nums[i-k]] == 0:
                seen.pop(nums[i-k])
        
            if len(seen) == k:
                maximum = max(maximum,sum)
        
        return maximum