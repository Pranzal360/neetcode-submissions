class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counter =0 
        arr= []
        for i in range(len(nums)):
          for j in range(i):
            if(nums[i]+nums[j] == target):
              arr.append(i)
              arr.append(j)
        arr.sort()
        return arr