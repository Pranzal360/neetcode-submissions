class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        #print(nums[0:stop])
        sum =0
        for i in range(n):
            stop =n
            for j in range(i,n):
                #print(nums[i:stop])
                a= len(set(nums[i:stop]))
                sum += a ** 2
                stop-=1
        return sum