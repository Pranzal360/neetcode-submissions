class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res = []
        for num in nums1:
            for num2 in nums2:
                if num == num2 :
                    res.append(num)
        return list(set(res))