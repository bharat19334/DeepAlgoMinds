class Solution(object):
    def subArrayRanges(self, nums):
        
        ans=0
        n=len(nums)

        for i in range(n):
            maxi=nums[i]
            mini=nums[i]

            for j in range(i,n):
                maxi=max(maxi,nums[j])
                mini=min(mini,nums[j])
                ans+=maxi-mini

        return ans
        