class Solution:
    def isPalindrome(self, s: str) -> bool:
        # import re
        # print(" len of s : ",len(s))
        print(" s : ",s)
        for i in s:
            if not i.isalnum():
                s=s.replace(i,"")

        print(" s : ",s)
        i = 0
        j = len(s)-1

        while i < j:
            if s[i].lower() == s[j].lower():
                print('s[i] : ',s[i].lower())
                print('s[j] : ',s[j].lower())
                i += 1
                j -= 1
            elif s[i] == s[j] == " ":
                i += 1
                j -= 1
            else:
                return False

        return True



