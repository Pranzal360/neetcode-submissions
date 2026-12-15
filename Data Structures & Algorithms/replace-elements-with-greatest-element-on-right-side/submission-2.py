class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        counter =0;
        stack =[]
       
        for index,val in enumerate(arr):
            greatest = 0;
            #print(arr[index:],max(arr[index:]))
            stack.append(max(arr[index:]))
        stack.append(-1)
        stack.pop(0)
        return stack