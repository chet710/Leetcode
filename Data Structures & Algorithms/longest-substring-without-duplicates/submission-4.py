class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # print(s)
        # print("length of the string : ",len(s))

        uni = set()
        count = 0
        max_char = 0
        i = 0
        j = 0
        while j < len(s) :
            if s[j] not in uni:
                uni.add(s[j])
                max_char = max(max_char, len(uni))
                j += 1

            else:
                uni.remove(s[i])
                i += 1
            
        # print("max_char : ",max_char)
        # print("uni : ",uni)
        return max_char