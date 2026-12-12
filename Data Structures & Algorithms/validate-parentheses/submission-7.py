class Solution:
    def isValid(self, s: str) -> bool:

        all = {
          "{":"}",
          "(":")",
          "[":"]"
        }
        open = ['{','(','[']
        result = False;
        setOpen = set(open)


        ins = []
        for paran in s:
          if paran in setOpen:
            ins.append(paran)
          elif paran not in setOpen:
            #print(IGNORECASE)
            if len(ins) == 0:
              return False
            lastValue = ins[-1]
            
            #print(f'{lastValue} expects {all.get(lastValue)} recieved {paran}')
            if all.get(lastValue) == paran:
              ins.remove(lastValue)
            else: 
              return False
          # print(f'if {paran} expect {all.get(paran)} or {open
        if len(ins) == 0:
          result= True
        return result;