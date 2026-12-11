class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        print(s)
        print(t)
        sorted_text = ''.join(sorted(s))
        sorted_text2 = ''.join(sorted(t))
        # xyz = sorted(s)
        # abc = '='.join(xyz)
        # print(xyz)
        # print(abc)
        if sorted_text==sorted_text2:
            return True
        else:
            return False