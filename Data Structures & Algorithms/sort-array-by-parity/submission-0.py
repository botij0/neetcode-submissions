class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        result = deque()
        for n in nums:
            if n % 2 == 0:
                result.appendleft(n)
            else:
                result.append(n)
        
        return list(result)