class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        res = []
        tmp = heights.copy()
        for index,value in enumerate(names):
            remove = max(heights)
            deleteIndex = tmp.index(remove)
            res.append(names[deleteIndex])
            heights.remove(remove)
        return res