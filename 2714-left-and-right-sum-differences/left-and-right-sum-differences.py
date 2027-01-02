class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
       
        leftSum = [0]
        for i in range(len(nums)-1):
            leftSum.append(leftSum[i] + nums[i])
        rightSum = [0]
        for i in range(len(nums)-1,0,-1):
            rightSum.insert(0,(nums[i] + rightSum[0]))

        ans = []

        for i in range(len(nums)):
            ans.append(abs(leftSum[i] - rightSum[i]))
        return ans
        
        


        

