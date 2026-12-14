class Solution:
    def maxFrequency(self, nums, k):
        nums.sort()

        total = 0
        left = 0
        result = 1

        for right in range(len(nums)):
            total += nums[right]

            while nums[right] * (right - left + 1) - total > k:
                total -= nums[left]
                left += 1

            result = max(result, right - left + 1)

        return result
