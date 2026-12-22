class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        sortH = sorted(heights)
        count =0
        for index,height in enumerate(heights):
            #print(height,sortH[index])
            if height != sortH[index]:
                count +=1
        return count