class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        mylist={")" : "(","]" : "[","}" : "{"}

        for character in s:
            if character in mylist:
                if stack and mylist[character]==stack[-1] :
                    stack.pop()
                else:
                    return False
            else:
                stack.append(character)

        if (not stack):
            return True
        else:
            return False
                

        