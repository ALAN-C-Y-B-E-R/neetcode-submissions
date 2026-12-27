class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        asmp={}
        for i in strs:
            x="".join(sorted(i))
            if x in asmp:
                asmp[x].append(i)
            else:
                asmp[x]=[i]
        ans=list(asmp.values())
        return ans
