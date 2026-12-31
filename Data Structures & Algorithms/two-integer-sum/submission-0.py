class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}

        for i in range(len(nums)):
            goal = target - nums[i]
            if goal not in dic:
                dic[nums[i]] = i
            else:
                return [dic.get(goal), i]