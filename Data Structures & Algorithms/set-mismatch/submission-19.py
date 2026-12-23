class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        n = len(nums)
        sum_now = sum(nums)
        sum_expected= (n*(n+1)//2)
        sum_unique = sum(set(nums))
        expected = sum_expected - sum_unique
        duplicate = sum_now-sum_unique

        return [duplicate,expected]