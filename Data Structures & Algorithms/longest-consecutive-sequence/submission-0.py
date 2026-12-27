class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numsset=set(nums)
        lr=0
        for i in numsset:
            if(i-1) not  in numsset:
                curr=i
                currstrk=1
                while curr+1 in numsset:
                    curr=curr+1
                    currstrk=currstrk+1
                lr=max(lr,currstrk)
        return lr         

               

                

        