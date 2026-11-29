class Solution:
    def largestSubarray(self, nums: List[int], k: int) -> List[int]:
        result = [0 for _ in range(k)]
        for i in range(len(nums) - k + 1):
            # print(nums[i:i+k], result)
            for j in range(k):
                if nums[i:i+k][j] > result[j]:
                    result = nums[i:i+k]
                else:
                    break
        return result