class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count = 0;
        for index,person in enumerate(details):
            if int(person[11:13]) > 60:
                count+=1
        return count;