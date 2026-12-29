class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for index,values in enumerate(nums):
            if values>=target:
                return index

        return len(nums)