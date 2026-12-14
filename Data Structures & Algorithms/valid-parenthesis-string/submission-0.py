class Solution:
    def checkValidString(self, s: str) -> bool:
        openStack = [] 
        starStack = []

        for i in range(len(s)):
            if s[i] == ")": # need to pop from either the openstack or the star stack, depending on whether or not there are still  
                if openStack: 
                    openStack.pop()
                elif starStack: 
                    starStack.pop()
                else:
                    return False
            elif s[i] == "(": 
                openStack.append(i)
            else: # s[i] == "#"
                starStack.append(i)
        

        while openStack and starStack: 
            if openStack.pop() > starStack.pop():
                return False 
        return not openStack
            