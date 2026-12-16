class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        main =[]
        
        for i in range(numRows+1):
            jlist=[] 
            for j in range(i):   
                if j == 0 or j == i-1:
                    jlist.append(1)
                else: 
                    if main:
                        value=main[i-2]
                        sum = value[j-1]+value[j]
                        jlist.append(sum)
                        
            if jlist:
                main.append(jlist)
        return main