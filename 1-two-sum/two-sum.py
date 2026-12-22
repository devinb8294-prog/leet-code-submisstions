class Solution:
    def twoSum(self, nums: list[int], target: int):
        numMap = {}

        #Passing time
        for i in range(len(nums)):
            if (target - nums[i]) in numMap:
                return [numMap[target-nums[i]],i]
            else:
                numMap[nums[i]] = i
        

        