class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        print(s)
        print("length of the string : ",len(s))

        charset = set()
        count = 0
        l = 0

        for r in range(len(s)):
            while s[r] in charset:
                charset.remove(s[l])
                l = l + 1
            charset.add(s[r])
            count = max(count, r - l + 1)

        return count