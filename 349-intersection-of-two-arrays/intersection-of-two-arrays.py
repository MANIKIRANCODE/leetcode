class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        # lis = []
        
        # for i in nums1:
        #     for j in nums2:
        #         if i==j:
        #             lis.append(i)
        # result = set(lis)
        
        # return sorted(result)
        result = []
        for i in nums1:
            if i in nums2 and  i not in result:
                result.append(i)
        return sorted(result)