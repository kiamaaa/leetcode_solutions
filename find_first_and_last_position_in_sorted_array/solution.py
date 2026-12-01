class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        low = 0
        high = len(nums) - 1
        result_left = -1

        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                result_left = mid
                high = mid - 1
            elif nums[mid] > target:
                high = mid -1
            else:
                low = mid + 1    

        low1 = 0
        high1 = len(nums) - 1
        result_right = -1

        while low1 <= high1:
            mid1 = (low1 + high1) // 2
            if nums[mid1] == target:
                result_right = mid1
                low1 = mid1 + 1
            elif nums[mid1] > target:
                high1 = mid1 -1
            else:
                low1 = mid1 + 1


        return [result_left,result_right]                        

        