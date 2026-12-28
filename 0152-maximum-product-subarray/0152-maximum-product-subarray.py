class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res=max(nums)
        cur_min=1
        cur_max=1
        for i in range(len(nums)):
            tmp1=cur_max*nums[i]
            tmp2=cur_min*nums[i]
            cur_max=max(tmp1,nums[i],tmp2)
            cur_min=min(tmp1,nums[i],tmp2)
            res=max(res,cur_max)
        return res