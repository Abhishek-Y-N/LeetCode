class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        freq={}
        for i in range(len(nums)):
            req=target-nums[i]
            if req in freq:
                return freq[req],i

            freq[nums[i]]=i
        
