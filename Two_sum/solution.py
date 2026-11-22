class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen ={}
        for i in range(len(nums)):
            complemented = target - nums[i]
            if complemented in seen:
                return seen[complemented] , i
            else:
                seen[nums[i]] = i