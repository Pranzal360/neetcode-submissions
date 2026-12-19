class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        loopSize = len(min(strs))
        final = ''
        breakall = False;
        for i in range(loopSize):
            word = strs[0][i]
            #print(word)
            for index,string in enumerate(strs):
                #print(len(strs))
                if word == string[i] :
                    #print(word,string,index)
                    if index == len(strs)-1:
                        final += word
                else: 
                    breakall = True;
                    break;
            if breakall:
                break
        return final