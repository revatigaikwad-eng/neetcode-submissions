class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
# first check if the straing are of equal length if not return false
        if len(s)!=len(t):
            return False
# now create hashmaps (dictionaries in python)          
        countS,countT={},{}
#iterate each character of the string till its end (length) 
        for i in range(len(s)):
# for every character iterated in string s  increase count by 1 (meaning add it to dictionary)
            countS[s[i]]= 1+ countS.get(s[i],0) #get method is used becuz if the character does not exist in the hashmap  it will throw key error by using get method we get the return value as 0 and not error 
# repeate for string T
            countT[t[i]]=1+countT.get(t[i],0)
# now iterate through string s if its anagram it will have same no of occurences to that of string t
        for c in countS:    #if not,it will return false
            if countS[c]!=countT.get(c,0):
                return False
        return True
