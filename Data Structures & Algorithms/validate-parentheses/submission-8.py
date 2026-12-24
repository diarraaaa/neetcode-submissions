class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        mylist={")" : "(","]" : "[","}" : "{"}

        for character in s:
            if character in mylist:
                if stack and stack[-1]==mylist[character]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(character)
        return True if not stack else False

        