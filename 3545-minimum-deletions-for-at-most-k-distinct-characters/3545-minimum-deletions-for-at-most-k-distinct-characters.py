class Solution(object):
    def minDeletion(self, s, k):
        
        hash_dict = {}
        for ch in s:
            if ch not in hash_dict:
                hash_dict[ch]=1
            else:
                hash_dict[ch]+=1

        arr=list(hash_dict.values())
        arr.sort()

        ans=0
        while len(arr)>k:
            ans+=arr[0]
            arr.pop(0)

        return ans
        