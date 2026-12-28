class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        ans=[0]*len(nums)
        odd=1
        even=0
        for i in range(len(nums)):
            if nums[i]>=0:
                ans[even]=nums[i]
                even+=2
            else:
                ans[odd]=nums[i]
                odd+=2
        return ans