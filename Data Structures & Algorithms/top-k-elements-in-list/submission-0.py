class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq={}
        for i in nums:
            if i in freq:
                freq[i]=freq[i]+1
            else:
                freq[i]=1
        pairs=[]
        for i,j in freq.items():
            pairs.append((j,i))
        pairs.sort(reverse=True)
        res=[]
        for i in range(k): 
            res.append(pairs[i][1]) 
        return res       

