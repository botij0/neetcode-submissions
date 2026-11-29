class Solution:
    def largestSubarray(self, nums: List[int], k: int) -> List[int]:
        greatest, greatest_index = -1, -1
        for i in range(len(nums) - k + 1):
            num = nums[i]
            if num > greatest:
                greatest = num
                greatest_index = i
        return nums[greatest_index: greatest_index+k]