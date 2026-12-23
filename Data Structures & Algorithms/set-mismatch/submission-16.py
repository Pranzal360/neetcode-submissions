class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        temp = sorted(nums)
        #print(temp,nums)
        for index,num in enumerate(nums):
            if index+1 not in nums:
                expected = index+1
            if nums.count(num) != 1:
                duplicate= num
        return [duplicate,expected]