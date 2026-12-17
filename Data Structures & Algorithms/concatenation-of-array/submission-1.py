class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        a = []
        for i in range(len(nums)*2):
            
            if i > len(nums)-1:
                ind= abs(len(nums)-i)
                a.append(nums[ind])
            else:
                print(1)
                a.append(nums[i])
        return a