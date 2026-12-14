
from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in seen:
                return [seen[complement], i]

            seen[nums[i]] = i


# Test the solution
obj = Solution()

nums = [2, 7, 11, 15]
target = 9

print(obj.twoSum(nums, target))
