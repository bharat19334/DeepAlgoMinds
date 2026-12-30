class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        
        hash_dict = {}
        for i in range(0,len(arr)):
            hash_dict[arr[i]] = hash_dict.get(arr[i],0)+1

        all_distinct_val = []
        for key,val in hash_dict.items():
            
            if val == 1:
                all_distinct_val.append(key)
        
        if len(all_distinct_val) < k:
            return ""
            
        return all_distinct_val[k-1]