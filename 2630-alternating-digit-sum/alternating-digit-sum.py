class Solution:
    def alternateDigitSum(self, n: int) -> int:
        digits = [int(num) for num in str(n)]

        sign = 1

        ans = 0

        for num in digits:
            ans += (num * sign)
            sign = (sign * -1)
        
        return ans