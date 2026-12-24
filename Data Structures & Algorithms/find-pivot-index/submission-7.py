class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        totalSum = sum(nums)
        sumLeft = 0
        for index,num in enumerate(nums): 
            # print(nums[index:])

            if sumLeft == totalSum - sumLeft - num:
                return index
            sumLeft +=num
        return -1