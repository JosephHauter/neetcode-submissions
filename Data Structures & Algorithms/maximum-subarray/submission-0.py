class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # kade algo to find maximum subarry instead of sliding window
        curr = 0
        most = nums[0]

        for i in range(len(nums)):
            # if less than 0 sum just restart window ends we find next positive num
            if curr < 0:
                curr = 0
            curr+=nums[i]
            most = max(most, curr)
        return most