class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sm={}
        tm={}
        for i in s:
            if i in sm:
                sm[i]=sm[i]+1
            else:
                sm[i]=1
        for i in t:
            if i in tm:
                tm[i]=tm[i]+1
            else:
                tm[i]=1
        if sm==tm:
            return True
        else:
            return False            
        