class Solution(object):
    def maxProduct(self, nums):
        
        max1 = 0
        max2 = 0
        for x in nums:
            v = abs(x)
            if v > max1:
                max2 = max1
                max1 = v
            elif v > max2:
                max2 = v

        return max1 * max2 * 100000