class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    #we need to use sets
        set_s= {}
        set_t= {}
        if len(s)!=len(t):
            return False
        for i in range(len(s)):
            if s[i] not in set_s:
                set_s[s[i]]=1
            else:
                set_s[s[i]]+=1
            
            if t[i] not in set_t:
                set_t[t[i]]=1
            else:
                set_t[t[i]]+=1
        return(set_s==set_t)

