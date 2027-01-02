class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        hash = {}
        for i in nums:
            if i not in hash:
                hash[i] = 1

        for i in nums:
            if int(str(i)[::-1]) not in hash:
                return i
        return -1