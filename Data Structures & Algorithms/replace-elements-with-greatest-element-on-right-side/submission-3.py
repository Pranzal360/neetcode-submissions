class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        stack =[]
        for index,val in enumerate(arr):
            stack.append(max(arr[index:]))
        stack.append(-1)
        stack.pop(0)
        return stack