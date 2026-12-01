class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        freq={}
        s=0
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
            
        for i in freq:
            if freq[i]==1:
                s+=i
            
        return s