class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_length = 0
        left = 0
        total = 0

        for right in range(len(nums)):
            total += nums[right]
            if total >= target:
                if min_length == 0:
                    min_length = right - left + 1
                else:
                    min_length = min(min_length, right - left + 1)
                while total >= target:
                    min_length = min(min_length, right - left + 1)
                    total -= nums[left]
                    left += 1

        
        return min_length