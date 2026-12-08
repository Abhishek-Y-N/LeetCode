class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:
        mid=nums[len(nums)//2]
        count=0
        for i in nums:
            if i==mid:
                count+=1
        
        return count==1