class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels = ['a','e','i','o','u']
        res=[]
        for query in queries:
            stop,start = query[1],query[0]
            select = words[start:stop+1]
            tmp=[];
            for word in select:
                if word[0] in vowels and word[-1] in vowels:
                    tmp.append(word)
            res.append(len(tmp))
        return res