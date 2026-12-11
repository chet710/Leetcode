class Solution:
    def isPalindrome(self, s: str) -> bool:
        # print(s)
        # # s = ''.join(s.split())
        # s = "".join(ch for ch in s if ch.isalpha())
        # s = s.lower()
        # print(s)
        # i=0
        # j = len(s)-1
        # print("len of j :",j)
        # out = ''
        # while i<j :
        #     if s[i] != s[j]:
        #         return False
        #     i = i+1
        #     j = j-1

        # return True

        s = "".join(ch for ch in s if ch.isalnum()).lower()
        # s = s.lower()

        return s == s[::-1]

        # print(out)
        # return True