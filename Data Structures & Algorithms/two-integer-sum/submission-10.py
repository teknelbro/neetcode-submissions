class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, a in enumerate(nums):
            if target - a in nums[i+1:len(nums)]:
                for j, b in enumerate(nums[i+1:len(nums)]):
                    if b == target - a:
                        return [i,j+i+1]