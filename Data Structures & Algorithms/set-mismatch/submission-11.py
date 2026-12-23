class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        numbers =[]
        l= len(nums)  
        ind =0
        while ind < l:
            numbers.append(ind+1)
            jnd=0
            while (jnd<len(nums)):
                if (nums[jnd]==ind+1):
                    nums.pop(jnd)
                    numbers.pop()
                    break
                jnd+=1
            ind+=1
        return [nums[0], numbers[0]]