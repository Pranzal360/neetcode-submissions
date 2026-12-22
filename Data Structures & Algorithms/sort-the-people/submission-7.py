class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        res = []
        for _,name in sorted(zip(heights,names),reverse=True):
            res.append(name)
        return res