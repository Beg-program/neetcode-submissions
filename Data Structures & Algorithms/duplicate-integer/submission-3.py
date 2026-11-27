class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # okay I think what I would do is to first of all sort the array
        nums = sorted(nums)
        for i in range(len(nums)):
            if i != len(nums) - 1:
                if nums[i] == nums[i+1]:
                    return True
            i = i + 1
        return False