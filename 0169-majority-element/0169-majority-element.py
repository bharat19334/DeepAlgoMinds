class Solution(object):
    def majorityElement(self, nums):
        hash_dict = {}
        for i in range(0,len(nums)):
            hash_dict[nums[i]] = hash_dict.get(nums[i],0)+1
        maxii = 0
        ans = 0
        for k,v in hash_dict.items():
            if v > maxii:
                maxii = v
                ans = k
        return ans
        
                