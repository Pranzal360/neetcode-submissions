class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        for index,num in enumerate(nums):
            if index+1 not in nums:
                expected = index+1
            if nums.count(num) != 1:
                duplicate= num
        return [duplicate,expected]