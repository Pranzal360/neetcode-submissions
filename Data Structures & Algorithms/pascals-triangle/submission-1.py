class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        main =[]
        
        for i in range(numRows+1):
            jlist=[] 
            for j in range(i):   
                #print(i,j)
                
                #sum = main[]
                if j == 0 or j == i-1:
                    #jlist.pop()
                   #print(i)
                    jlist.append(1)
                else: 
                    if main:
                        
                        #print("main",i,main)
                        value=main[i-2]
                        sum = value[j-1]+value[j]
                        jlist.append(sum)
                        #print(value[j-1],value[j])
                
                #print(f'i={i},j={j}')
                #print(jlist)
            #print(jlist)
            if jlist:
                main.append(jlist)
        return main