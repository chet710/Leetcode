class Solution:
    def validPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s)-1

        print("s : ",s)
        print("Len of s : ",len(s))

        for char in s:
            if not char.isalnum():
                s = s.replace(char,"")

        print("s after removing non alpha numeric characters : ",s)

        while i < j:
            if s[i] != s[j]:
                print("i : ",i)
                print("j : ",j)
                skip_left = s[i+1:j+1]
                skip_right = s[i:j]
                print("skip left : ",skip_left)
                print("skip left [::-1] : ",skip_left[::-1])
                print("skip right : ",skip_right)
                print("skip right [::-1] : ",skip_right[::-1])
                return skip_left == skip_left[::-1] or skip_right == skip_right[::-1]
            i += 1
            j -= 1
        
        return True
        