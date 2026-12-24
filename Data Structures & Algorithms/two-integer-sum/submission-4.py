class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, num in enumerate(nums):
            for inner_i in range(i+1, len(nums)):
                if nums[inner_i] + num == target:
                    return [i, inner_i]