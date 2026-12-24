class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}
        for initial, num in enumerate(nums):
            if (target - num) in nums[initial+1:len(nums)]:
                print("match found")
                for i, v in enumerate(nums[initial+1:len(nums)]):
                    d[v] = i
                return [initial, d.get((target - num)) + initial + 1]